# Quick Start Guide

## Installation (Quick)

```bash
# 1. Clone the repo
git clone https://github.com/Vikas8346/Echo-Report-Analyzer.git
cd Echo-Report-Analyzer

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser
# Navigate to: http://localhost:5000
```

## Test the Application

1. Click on "Normal" sample report button
2. Click "Analyze Report"
3. View the color-coded results

## Key Features to Try

- **Paste Text**: Try pasting your own echo report
- **Upload File**: Upload a TXT, PDF, or DOCX file
- **Sample Reports**: Test all 5 sample reports (Normal, Reduced EF, Valve Disease, Dilated Chambers, Multiple Issues)
- **Print**: Use the print button to generate a PDF

## Troubleshooting

### Port 5000 already in use
```bash
# Change port in app.py, line 120:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Missing dependencies
```bash
pip install -r requirements.txt --upgrade
```

### File upload not working
- Check file size (max 16MB)
- Ensure file format is TXT, PDF, or DOCX

## Running Tests

```bash
pytest tests/ -v
```

## Production Deployment

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

## Common Issues

**Issue**: "Module not found" error  
**Solution**: Make sure virtual environment is activated and dependencies are installed

**Issue**: PDF extraction fails  
**Solution**: Ensure PyPDF2 is installed: `pip install PyPDF2`

**Issue**: No data extracted  
**Solution**: Check that the report contains standard medical terminology and measurements

## Getting Help

- Check the [full README](README.md)
- Open an [issue](https://github.com/Vikas8346/Echo-Report-Analyzer/issues)
- Review [sample reports](sample_reports/) for expected format
