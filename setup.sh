#!/bin/bash

# Echo Report Analyzer Setup Script
# This script automates the installation process

echo "🫀 Echo Report Analyzer - Setup Script"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

if [ $? -eq 0 ]; then
    echo "✅ Virtual environment created"
else
    echo "❌ Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
echo ""
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Optional: Install spaCy model
echo ""
read -p "Do you want to install spaCy NLP model (en_core_web_sm)? This is optional but recommended. (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📥 Installing spaCy model..."
    python -m spacy download en_core_web_sm
    if [ $? -eq 0 ]; then
        echo "✅ spaCy model installed"
    else
        echo "⚠️  spaCy model installation failed (optional - app will still work)"
    fi
fi

# Create uploads directory
echo ""
echo "📁 Creating uploads directory..."
mkdir -p uploads

# Run tests
echo ""
read -p "Do you want to run tests to verify installation? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🧪 Running tests..."
    pytest tests/ -v
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the app: python app.py"
echo "  3. Open browser: http://localhost:5000"
echo ""
echo "For more information, see README.md or QUICKSTART.md"
