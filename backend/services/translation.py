from googletrans import Translator
from typing import Dict, List, Any
import time

class TranslationService:
    def __init__(self):
        self.translator = Translator()
    
    def translate(self, text: str, source_language: str = None, target_language: str = 'en') -> Dict[str, Any]:
        """Translate text from source language to target language."""
        try:
            if not text or not text.strip():
                            return {
                'translated_text': '',
                'source_language': source_language,
                'target_language': target_language
            }
            
            # Add delay to avoid rate limiting
            time.sleep(1)
            
            # Perform translation
            result = self.translator.translate(
                text,
                src=source_language,
                dest=target_language
            )
            
            return {
                'translated_text': result.text,
                'source_language': result.src,
                'target_language': result.dest,
                'original_text': text
            }
            
        except Exception as e:
            print(f"Error translating text: {e}")
            return {
                'translated_text': text,
                'source_language': source_language,
                'target_language': target_language,
                'error': str(e)
            }
    
    def translate_segments(self, segments: List[Dict[str, Any]], source_language: str = None, target_language: str = 'en') -> List[Dict[str, Any]]:
        """Translate a list of segments while preserving timestamps."""
        try:
            translated_segments = []
            
            for segment in segments:
                translation_result = self.translate(
                    segment.get('text', ''),
                    source_language,
                    target_language
                )
                
                translated_segment = {
                    'id': segment.get('id'),
                    'start': segment.get('start', 0),
                    'end': segment.get('end', 0),
                    'original_text': segment.get('text', ''),
                    'translated_text': translation_result.get('translated_text', ''),
                    'words': segment.get('words', [])
                }
                
                translated_segments.append(translated_segment)
            
            return translated_segments
            
        except Exception as e:
            print(f"Error translating segments: {e}")
            return segments 