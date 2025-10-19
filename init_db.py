"""
Database initialization script.
Run this script to create database tables.
"""

from app import app, db

def init_db():
    """Initialize database tables."""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("✅ Database tables created successfully!")
        print("📊 Database file: echo_analyzer.db")

if __name__ == '__main__':
    init_db()
