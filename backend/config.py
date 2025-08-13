import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB max file size
    
    # Upload settings
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'mp3', 'wav', 'm4a', 'flac', 'ogg', 'aac'}
    
    # Whisper settings
    WHISPER_MODEL = 'base'  # Options: tiny, base, small, medium, large
    WHISPER_LANGUAGE = None  # Auto-detect
    
    # Translation settings
    TRANSLATION_SOURCE_LANGUAGES = ['ti', 'am']  # Tigrinya, Amharic
    TRANSLATION_TARGET_LANGUAGE = 'en'  # English
    
    # Audio processing settings
    SAMPLE_RATE = 16000
    CHUNK_DURATION = 30  # seconds per chunk for processing
    
    # CORS settings
    CORS_ORIGINS = ['http://localhost:5173', 'http://127.0.0.1:5173']
    
    @staticmethod
    def init_app(app):
        # Create upload directory if it doesn't exist
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True) 