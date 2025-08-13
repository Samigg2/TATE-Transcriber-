from typing import Dict, List, Optional

class LanguageUtils:
    """Utilities for language detection and mapping"""
    
    # Language code mappings
    LANGUAGE_CODES = {
        'tigrinya': 'ti',
        'amharic': 'am',
        'english': 'en',
        'auto': 'auto'
    }
    
    # Reverse mapping
    LANGUAGE_NAMES = {
        'ti': 'tigrinya',
        'am': 'amharic',
        'en': 'english',
        'auto': 'auto'
    }
    
    # Whisper language codes
    WHISPER_LANGUAGES = {
        'tigrinya': 'ti',
        'amharic': 'am',
        'english': 'en'
    }
    
    # Google Translate language codes
    GOOGLE_LANGUAGES = {
        'tigrinya': 'ti',
        'amharic': 'am',
        'english': 'en'
    }
    
    @staticmethod
    def get_language_code(language_name: str) -> str:
        """Convert language name to code"""
        return LanguageUtils.LANGUAGE_CODES.get(language_name.lower(), 'auto')
    
    @staticmethod
    def get_language_name(language_code: str) -> str:
        """Convert language code to name"""
        return LanguageUtils.LANGUAGE_NAMES.get(language_code.lower(), 'unknown')
    
    @staticmethod
    def get_whisper_language_code(language: str) -> Optional[str]:
        """Get Whisper-specific language code"""
        return LanguageUtils.WHISPER_LANGUAGES.get(language.lower())
    
    @staticmethod
    def get_google_language_code(language: str) -> Optional[str]:
        """Get Google Translate-specific language code"""
        return LanguageUtils.GOOGLE_LANGUAGES.get(language.lower())
    
    @staticmethod
    def is_supported_language(language: str) -> bool:
        """Check if language is supported"""
        return language.lower() in LanguageUtils.LANGUAGE_CODES
    
    @staticmethod
    def get_supported_languages() -> List[Dict[str, str]]:
        """Get list of supported languages"""
        return [
            {'code': 'ti', 'name': 'Tigrinya'},
            {'code': 'am', 'name': 'Amharic'},
            {'code': 'en', 'name': 'English'},
            {'code': 'auto', 'name': 'Auto-detect'}
        ]
    
    @staticmethod
    def normalize_language_code(code: str) -> str:
        """Normalize language code to standard format"""
        code = code.lower().strip()
        
        # Handle common variations
        if code in ['tigrinya', 'tigrigna', 'tig']:
            return 'ti'
        elif code in ['amharic', 'amhara', 'amh']:
            return 'am'
        elif code in ['english', 'eng']:
            return 'en'
        elif code in ['auto', 'automatic', 'detect']:
            return 'auto'
        
        return code 