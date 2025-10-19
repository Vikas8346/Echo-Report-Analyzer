"""
Echo Report Analyzer - Flask Web Application
Main application file with routes and file handling.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import os
from werkzeug.utils import secure_filename
from models.extractor import EchoExtractor
from models.user import db, User
from datetime import datetime
import traceback
import re

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///echo_analyzer.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}

# Create upload folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize extractor
extractor = EchoExtractor(use_nlp=False)  # Set to True if spaCy model is installed


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_file(filepath):
    """
    Extract text from uploaded file based on extension.
    
    Args:
        filepath: Path to uploaded file
        
    Returns:
        Extracted text string
    """
    ext = filepath.rsplit('.', 1)[1].lower()
    
    try:
        if ext == 'txt':
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif ext == 'docx':
            from docx import Document
            doc = Document(filepath)
            return '\n'.join([paragraph.text for paragraph in doc.paragraphs])
        
        elif ext == 'pdf':
            from PyPDF2 import PdfReader
            reader = PdfReader(filepath)
            text = ''
            for page in reader.pages:
                text += page.extract_text() + '\n'
            return text
        
    except Exception as e:
        print(f"Error extracting text from file: {str(e)}")
        return None
    
    return None


@app.route('/')
def index():
    """Render modern homepage."""
    return render_template('index_modern.html')


@app.route('/features')
def features():
    """Interactive features showcase page."""
    return render_template('features.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze echo report text or uploaded file.
    Accepts both form data (text) and file uploads.
    
    Returns:
        JSON response with extracted data or error message
    """
    try:
        report_text = None
        
        # Debug logging
        print(f"DEBUG: request.form keys: {list(request.form.keys())}")
        print(f"DEBUG: request.files keys: {list(request.files.keys())}")
        if 'report_text' in request.form:
            text_value = request.form['report_text']
            print(f"DEBUG: report_text length: {len(text_value)}, stripped length: {len(text_value.strip())}")
            print(f"DEBUG: report_text preview: {text_value[:100]}")
        
        # Check if text was provided directly
        if 'report_text' in request.form and request.form['report_text'].strip():
            report_text = request.form['report_text']
        
        # Check if file was uploaded
        elif 'file' in request.files:
            file = request.files['file']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Extract text from file
                report_text = extract_text_from_file(filepath)
                
                # Clean up uploaded file
                try:
                    os.remove(filepath)
                except:
                    pass
                
                if not report_text:
                    return jsonify({
                        'error': 'Failed to extract text from file. Please try a different file or paste text directly.'
                    }), 400
        
        # Validate input
        if not report_text or len(report_text.strip()) < 10:
            return jsonify({
                'error': 'Please provide valid echo report text (at least 10 characters) or upload a file.'
            }), 400
        
        # Analyze the report
        results = extractor.analyze_report(report_text)
        
        # Check if analysis returned an error
        if 'error' in results:
            return jsonify(results), 400
        
        # Add original text to results
        results['original_text'] = report_text[:500]  # First 500 chars for reference
        
        return jsonify(results), 200
    
    except Exception as e:
        print(f"Error in analyze endpoint: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            'error': f'An error occurred while processing the report: {str(e)}'
        }), 500


@app.route('/sample/<int:sample_id>')
def get_sample(sample_id):
    """
    Get a sample echo report for testing.
    
    Args:
        sample_id: Sample report number (1-5)
        
    Returns:
        JSON with sample report text
    """
    sample_reports_dir = 'sample_reports'
    sample_file = f'sample_report_{sample_id}.txt'
    filepath = os.path.join(sample_reports_dir, sample_file)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'Sample report not found'}), 404
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
        return jsonify({'text': text, 'sample_id': sample_id}), 200
    except Exception as e:
        return jsonify({'error': f'Error reading sample: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'service': 'Echo Report Analyzer'}), 200


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error."""
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template('404.html'), 404


# ============================================================================
# Authentication Routes
# ============================================================================

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """User registration page and handler."""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # Get form data
        full_name = request.form.get('full_name', '').strip()
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        errors = []
        
        # Check required fields
        if not all([full_name, username, email, password, confirm_password]):
            errors.append('All fields are required.')
        
        # Username validation
        if len(username) < 3 or len(username) > 20:
            errors.append('Username must be between 3 and 20 characters.')
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            errors.append('Username can only contain letters, numbers, and underscores.')
        
        # Email validation
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            errors.append('Invalid email address.')
        
        # Password validation
        if len(password) < 8:
            errors.append('Password must be at least 8 characters long.')
        if not re.search(r'[A-Z]', password):
            errors.append('Password must contain at least one uppercase letter.')
        if not re.search(r'[a-z]', password):
            errors.append('Password must contain at least one lowercase letter.')
        if not re.search(r'[0-9]', password):
            errors.append('Password must contain at least one number.')
        
        # Password match
        if password != confirm_password:
            errors.append('Passwords do not match.')
        
        # Check if username or email already exists
        if User.query.filter_by(username=username).first():
            errors.append('Username already exists.')
        if User.query.filter_by(email=email).first():
            errors.append('Email already registered.')
        
        # If there are errors, flash them and return
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('signup.html')
        
        # Create new user
        try:
            new_user = User(
                username=username,
                email=email,
                full_name=full_name
            )
            new_user.set_password(password)
            
            db.session.add(new_user)
            db.session.commit()
            
            flash('Account created successfully! Please log in.', 'success')
            return redirect(url_for('login'))
        
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
            return render_template('signup.html')
    
    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page and handler."""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email_or_username = request.form.get('email_or_username', '').strip()
        password = request.form.get('password', '')
        remember = request.form.get('remember', False)
        
        if not email_or_username or not password:
            flash('Please provide both email/username and password.', 'error')
            return render_template('login.html')
        
        # Try to find user by email or username
        user = User.query.filter(
            (User.email == email_or_username.lower()) | 
            (User.username == email_or_username)
        ).first()
        
        if user and user.check_password(password):
            # Update last login
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            # Log in user
            login_user(user, remember=remember)
            flash(f'Welcome back, {user.full_name or user.username}!', 'success')
            
            # Redirect to next page or home
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid email/username or password.', 'error')
            return render_template('login.html')
    
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    """User logout handler."""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard page - modern design."""
    return render_template('dashboard_modern.html', user=current_user)


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error. Please try again.'}), 500


if __name__ == '__main__':
    # Run the Flask app
    # For production, use: gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
    # Or run: ./start_production.sh
    import os
    debug_mode = os.environ.get('FLASK_ENV', 'development') == 'development'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
