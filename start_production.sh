#!/bin/bash

# Production startup script for Echo Report Analyzer
# Uses Gunicorn WSGI server for production deployment

echo "🫀 Starting Echo Report Analyzer (Production Mode)"
echo "=================================================="
echo ""

# Check if gunicorn is installed
if ! command -v gunicorn &> /dev/null; then
    echo "❌ Gunicorn not found. Installing..."
    pip install gunicorn
fi

# Set production environment variables
export FLASK_ENV=production
export SECRET_KEY=${SECRET_KEY:-$(python3 -c 'import os; print(os.urandom(24).hex())')}

# Create uploads directory if it doesn't exist
mkdir -p uploads

# Start Gunicorn with optimized settings
echo "✅ Starting Gunicorn server..."
echo "📍 URL: http://0.0.0.0:5000"
echo "👷 Workers: 4"
echo "⏱️  Timeout: 120 seconds"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

gunicorn \
  --bind 0.0.0.0:5000 \
  --workers 4 \
  --threads 2 \
  --timeout 120 \
  --worker-class sync \
  --access-logfile - \
  --error-logfile - \
  --log-level info \
  --reload \
  app:app
