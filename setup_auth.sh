#!/bin/bash

# Echo Report Analyzer - Authentication Setup Script
# This script sets up the authentication system

echo "🚀 Setting up Echo Report Analyzer with Authentication..."
echo ""

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: Please run this script from the Echo-Report-Analyzer directory"
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q Flask-SQLAlchemy Flask-Login
if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Initialize database
echo ""
echo "🗄️ Initializing database..."
python init_db.py
if [ $? -eq 0 ]; then
    echo "✅ Database initialized successfully"
else
    echo "❌ Failed to initialize database"
    exit 1
fi

# Stop existing Gunicorn processes
echo ""
echo "🔄 Stopping existing server processes..."
pkill -9 gunicorn 2>/dev/null
sleep 1

# Start the server
echo ""
echo "🚀 Starting server..."
gunicorn --bind 0.0.0.0:5000 --workers 4 --threads 2 --timeout 120 --daemon app:app
sleep 2

# Check if server is running
echo ""
echo "🔍 Checking server status..."
response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/health)
if [ "$response" = "200" ]; then
    echo "✅ Server is running successfully!"
    echo ""
    echo "┌─────────────────────────────────────────────────────────┐"
    echo "│  🎉 Echo Report Analyzer is ready!                     │"
    echo "├─────────────────────────────────────────────────────────┤"
    echo "│  🌐 Access: http://localhost:5000                      │"
    echo "│  📝 Sign Up: http://localhost:5000/signup              │"
    echo "│  🔐 Login: http://localhost:5000/login                 │"
    echo "│  📊 Dashboard: http://localhost:5000/dashboard         │"
    echo "│  ❤️  Health: http://localhost:5000/health              │"
    echo "└─────────────────────────────────────────────────────────┘"
    echo ""
    echo "📋 Quick Start:"
    echo "   1. Open http://localhost:5000 in your browser"
    echo "   2. Click 'Sign Up' to create an account"
    echo "   3. Login with your credentials"
    echo "   4. Start analyzing echo reports!"
    echo ""
    echo "📚 Documentation:"
    echo "   - AUTHENTICATION_GUIDE.md - Complete auth guide"
    echo "   - FEATURES.md - Feature list"
    echo "   - README.md - Main documentation"
    echo ""
else
    echo "❌ Server failed to start properly"
    echo "Check the logs for errors"
    exit 1
fi
