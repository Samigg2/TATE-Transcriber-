import whisper
import json
import os
from typing import List, Dict, Any
from config import Config
from utils.audio_utils import load_audio, normalize_audio, split_audio_into_chunks, cleanup_chunk_files
from models.transcription_model import TranscriptionModel, TranscriptionResult, TranscriptionSegment, WordSegment

class TranscriptionService:
    def __init__(self):
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the Whisper model."""
        try:
            print(f"Loading Whisper model: {Config.WHISPER_MODEL}")
            self.model = whisper.load_model(Config.WHISPER_MODEL)
            print("Whisper model loaded successfully")
        except Exception as e:
            print(f"Error loading Whisper model: {e}")
            raise
    
    def transcribe(self, audio_file: str, language: str = None) -> Dict[str, Any]:
        """Transcribe an audio file using Whisper."""
        try:
            print(f"Starting transcription of: {audio_file}")
            
            # Transcribe the audio
            result = self.model.transcribe(
                audio_file,
                language=language,
                verbose=True,
                word_timestamps=True
            )
            
            # Process the result
            transcription_data = self._process_transcription_result(result)
            
            print(f"Transcription completed for: {audio_file}")
            return transcription_data
            
        except Exception as e:
            print(f"Error transcribing file {audio_file}: {e}")
            raise
    
    def transcribe_large_file(self, filepath: str, language: str = None) -> Dict[str, Any]:
        """Transcribe a large audio file by splitting it into chunks."""
        try:
            print(f"Starting chunked transcription of: {filepath}")
            
            # Split audio into chunks
            chunk_files = split_audio_into_chunks(filepath)
            
            if not chunk_files:
                raise Exception("Failed to split audio into chunks")
            
            # Transcribe each chunk
            all_segments = []
            all_words = []
            current_time_offset = 0
            
            for i, chunk_file in enumerate(chunk_files):
                print(f"Transcribing chunk {i+1}/{len(chunk_files)}")
                
                result = self.model.transcribe(
                    chunk_file,
                    language=language,
                    verbose=False,
                    word_timestamps=True
                )
                
                # Adjust timestamps for chunks
                for segment in result.get('segments', []):
                    segment['start'] += current_time_offset
                    segment['end'] += current_time_offset
                    all_segments.append(segment)
                
                # Adjust word timestamps
                for word in result.get('words', []):
                    word['start'] += current_time_offset
                    word['end'] += current_time_offset
                    all_words.append(word)
                
                current_time_offset += result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
            
            # Clean up chunk files
            cleanup_chunk_files(chunk_files)
            
            # Combine results
            combined_result = {
                'text': ' '.join([segment.get('text', '').strip() for segment in all_segments]),
                'segments': all_segments,
                'words': all_words,
                'language': result.get('language', language)
            }
            
            # Get audio metadata
            audio_metadata = self._get_audio_metadata(filepath)
            transcription_data = self._process_transcription_result(combined_result)
            
            print(f"Chunked transcription completed for: {filepath}")
            return transcription_data
            
        except Exception as e:
            print(f"Error in chunked transcription of {filepath}: {e}")
            # Clean up chunk files in case of error
            if 'chunk_files' in locals():
                cleanup_chunk_files(chunk_files)
            raise
    
    def _process_transcription_result(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """Process and format the transcription result."""
        try:
            text = result.get('text', '').strip()
            segments = result.get('segments', [])
            words = result.get('words', [])
            language = result.get('language', 'unknown')
            
            return {
                'text': text,
                'segments': segments,
                'words': words,
                'language': language,
                'word_count': len(words)
            }
            
        except Exception as e:
            print(f"Error processing transcription result: {e}")
            raise
    
    def _get_audio_metadata(self, filepath: str) -> Dict[str, Any]:
        """Get metadata about the audio file."""
        try:
            from utils.audio_utils import get_audio_metadata
            return get_audio_metadata(filepath) or {}
        except Exception as e:
            print(f"Error getting audio metadata: {e}")
            return {}
    
    def _calculate_confidence(self, segments: List[Dict[str, Any]]) -> float:
        """Calculate overall confidence score from segments."""
        try:
            if not segments:
                return 0.0
            
            total_confidence = sum(segment.get('avg_logprob', 0) for segment in segments)
            return total_confidence / len(segments)
        except Exception as e:
            print(f"Error calculating confidence: {e}")
            return 0.0
    
    def detect_language(self, filepath: str) -> str:
        """Detect the language of the audio file."""
        try:
            result = self.model.transcribe(filepath, language=None, verbose=False)
            return result.get('language', 'unknown')
        except Exception as e:
            print(f"Error detecting language: {e}")
            return 'unknown' 