"""
Configuration settings for Echo Report Analyzer
"""

import os


class Config:
    """Base configuration"""
    
    # Secret key for session management
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # File upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}
    
    # Application settings
    DEBUG = False
    TESTING = False
    
    # NLP settings
    USE_NLP = False  # Set to True if spaCy model is installed
    
    # Normal ranges for cardiac parameters
    NORMAL_RANGES = {
        'ejection_fraction': {'min': 55, 'max': 70, 'unit': '%'},
        'lvidd': {'min': 3.9, 'max': 5.3, 'unit': 'cm'},
        'lvids': {'min': 2.1, 'max': 4.0, 'unit': 'cm'},
        'left_atrium': {'min': 2.7, 'max': 4.0, 'unit': 'cm'},
        'right_atrium': {'min': 2.9, 'max': 4.5, 'unit': 'cm'},
        'right_ventricle': {'min': 2.0, 'max': 2.8, 'unit': 'cm'},
        'pa_pressure': {'min': 0, 'max': 35, 'unit': 'mmHg'},
    }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    
    # Override with environment variables in production
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(32)


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
