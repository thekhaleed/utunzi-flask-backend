import os
from datetime import timedelta

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "you-should-change-this"
    
    # Database
    SQLALCHEMY_DATABASE_URI = (
        "postgresql+psycopg2://utunzi:Utunzi2025@localhost:5432/utunzi_flaskdb"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT / Authentication
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY") or "change-this-too"
    JWT_TOKEN_LOCATION = ["cookies"]   # Only use cookies
    JWT_COOKIE_SECURE = False          # False for localhost; True in production (HTTPS)
    JWT_COOKIE_SAMESITE = "Lax"       # Required for cross-site requests
    JWT_COOKIE_CSRF_PROTECT = False    # Can enable later for extra protection
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)  # New exp per login
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30) # If you plan to support refresh tokens
