from limits import RateLimitItem
from dotenv import load_dotenv
from typing import Any
import secrets
import os

load_dotenv()

class SecretConfig:
    TESTING = False

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_SAMESITE = "Lax"

class Config:
    # --- database sqlalchemy-flask --- 
    SQLALCHEMY_DATABASE_URI = os.environ.get('SQLALCHEMY_DATABASE_URI')
    # --- Debug ---
    DEBUG = os.environ.get('DEBUG', False)
    # --- Secret Key ---
    SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_hex(32))
    # --- Port ---
    PORT = os.environ.get('PORT', 5000)
    # --- Host ---
    HOST = os.environ.get('HOST', '0.0.0.0')
