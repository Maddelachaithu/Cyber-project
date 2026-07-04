import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """
    Base Configuration class for Cyber Security Learning & Attack Simulation Platform.
    Adheres to 12-factor app principles by pulling secrets from environment variables.
    """
    # Secret Key for signing session cookies and CSRF protection
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_cyber_security_key_3847291')
    
    # Database Configuration
    # Fallback to local SQLite during development if MySQL URI is not provided
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '3306')
    DB_NAME = os.getenv('DB_NAME', 'cyber_security_platform')
    
    # SQLAlchemy Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL', 
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    
    # Avoid overhead of tracking modifications
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Security Configurations
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # File Upload constraints
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB limit
