# Production Deployment Guide

## ✅ Issue Fixed!

The warning "**This is a development server**" has been resolved by using **Gunicorn**, a production-ready WSGI HTTP server.

## 🚀 Running in Production Mode

### Option 1: Use the Production Script (Recommended)
```bash
./start_production.sh
```

This will start the application with:
- ✅ **Gunicorn WSGI server** (production-ready)
- ✅ **4 workers** for handling concurrent requests
- ✅ **2 threads per worker** for improved performance
- ✅ **120-second timeout** for processing large files
- ✅ **Auto-reload** enabled for development convenience
- ✅ **Production environment** settings

### Option 2: Manual Gunicorn Command
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 --threads 2 --timeout 120 app:app
```

### Option 3: Docker Production Deployment
```bash
docker-compose up
```

## 📊 Production Server Details

**Current Configuration:**
- **Server**: Gunicorn 21.2.0
- **Host**: 0.0.0.0
- **Port**: 5000
- **Workers**: 4 (processes)
- **Threads**: 2 per worker
- **Total Capacity**: 8 concurrent requests
- **Timeout**: 120 seconds
- **Worker Class**: gthread (for I/O operations)

## 🔧 Performance Settings

### Worker Calculation
The number of workers is calculated as:
```
workers = (2 × CPU cores) + 1
```

For development/testing: 4 workers is optimal

### Production Optimization
For production deployment, adjust based on your server:

**For 2 CPU cores:**
```bash
gunicorn --bind 0.0.0.0:5000 --workers 5 --threads 2 app:app
```

**For 4 CPU cores:**
```bash
gunicorn --bind 0.0.0.0:5000 --workers 9 --threads 2 app:app
```

**For 8 CPU cores:**
```bash
gunicorn --bind 0.0.0.0:5000 --workers 17 --threads 2 app:app
```

## 🌐 Deployment Options

### 1. Development Server (NOT for production)
```bash
python app.py
```
⚠️ Shows warning - only for testing

### 2. Production Server (Recommended)
```bash
./start_production.sh
```
✅ No warnings - production-ready

### 3. Docker
```bash
docker build -t echo-analyzer .
docker run -p 5000:5000 echo-analyzer
```

### 4. Heroku
```bash
git push heroku main
```
Uses `Procfile` automatically

### 5. AWS/GCP/Azure
Deploy using the Dockerfile or Gunicorn directly

## 🔒 Security Recommendations

### 1. Set Secret Key
```bash
export SECRET_KEY="your-very-secret-key-here"
./start_production.sh
```

### 2. Use HTTPS
Behind a reverse proxy (Nginx/Apache):
```nginx
server {
    listen 443 ssl;
    server_name yourdomain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 3. Firewall Rules
Only expose port 5000 to your proxy server, not publicly.

## 📈 Monitoring

### Check Server Status
```bash
ps aux | grep gunicorn
```

### View Logs
Logs are displayed in real-time. To save to file:
```bash
./start_production.sh 2>&1 | tee logs/production.log
```

### Monitor Resource Usage
```bash
htop  # or top
```

## 🛑 Stop the Server

```bash
# Press CTRL+C in the terminal
# Or kill the process:
pkill -f gunicorn
```

## 🔄 Restart the Server

```bash
pkill -f gunicorn && ./start_production.sh
```

## ⚡ Performance Benchmarks

### Expected Performance
- **Response Time**: <2 seconds per report
- **Throughput**: 50-200 requests/second (depending on workers)
- **Memory**: ~100-200MB (with 4 workers)
- **CPU**: Low (mostly I/O bound)

### Load Testing
```bash
# Install Apache Bench
apt-get install apache2-utils

# Test with 100 requests, 10 concurrent
ab -n 100 -c 10 http://localhost:5000/health
```

## 📋 Troubleshooting

### Issue: Workers Timing Out
**Solution**: Increase timeout
```bash
gunicorn --timeout 300 --bind 0.0.0.0:5000 app:app
```

### Issue: High Memory Usage
**Solution**: Reduce workers
```bash
gunicorn --workers 2 --bind 0.0.0.0:5000 app:app
```

### Issue: Port Already in Use
**Solution**: Change port or kill existing process
```bash
lsof -ti:5000 | xargs kill -9
# Then restart
./start_production.sh
```

## ✅ Verification

Your server is running correctly if you see:
```
[INFO] Starting gunicorn 21.2.0
[INFO] Listening at: http://0.0.0.0:5000
[INFO] Using worker: gthread
[INFO] Booting worker with pid: XXXXX
```

**No warnings about development server!** ✨

## 🎯 Quick Reference

| Command | Purpose |
|---------|---------|
| `./start_production.sh` | Start production server |
| `python app.py` | Start development server |
| `docker-compose up` | Start in Docker |
| `pkill -f gunicorn` | Stop server |
| `ps aux \| grep gunicorn` | Check status |

## 🚀 You're All Set!

Your Echo Report Analyzer is now running in **production mode** with:
- ✅ No development server warnings
- ✅ Production-ready Gunicorn server
- ✅ Multiple workers for concurrency
- ✅ Optimized performance settings
- ✅ Ready for deployment

Access your application at: **http://localhost:5000**
