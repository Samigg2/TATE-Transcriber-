from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class WordSegment:
    """Represents a single word with timing information"""
    word: str
    start_time: float
    end_time: float
    confidence: float
    language: str

@dataclass
class TranscriptionSegment:
    """Represents a segment of transcription with multiple words"""
    id: int
    start_time: float
    end_time: float
    text: str
    words: List[WordSegment]
    confidence: float
    language: str

@dataclass
class TranscriptionResult:
    """Complete transcription result"""
    file_id: str
    original_text: str
    segments: List[TranscriptionSegment]
    language: str
    confidence: float
    duration: float
    word_count: int
    created_at: datetime
    metadata: Dict[str, Any]

@dataclass
class TranslationResult:
    """Translation result"""
    original_text: str
    translated_text: str
    source_language: str
    target_language: str
    confidence: float
    segments: List[TranscriptionSegment]  # Maintain timing info
    created_at: datetime

@dataclass
class AudioFile:
    """Audio file information"""
    file_id: str
    filename: str
    file_path: str
    file_size: int
    duration: float
    format: str
    sample_rate: int
    channels: int
    uploaded_at: datetime

class TranscriptionModel:
    """Model for handling transcription data operations"""
    
    @staticmethod
    def create_word_segment(word: str, start: float, end: float, confidence: float, language: str) -> WordSegment:
        """Create a word segment from raw data"""
        return WordSegment(
            word=word,
            start_time=start,
            end_time=end,
            confidence=confidence,
            language=language
        )
    
    @staticmethod
    def create_transcription_segment(
        segment_id: int,
        start: float,
        end: float,
        text: str,
        words: List[WordSegment],
        confidence: float,
        language: str
    ) -> TranscriptionSegment:
        """Create a transcription segment"""
        return TranscriptionSegment(
            id=segment_id,
            start_time=start,
            end_time=end,
            text=text,
            words=words,
            confidence=confidence,
            language=language
        )
    
    @staticmethod
    def create_transcription_result(
        file_id: str,
        text: str,
        segments: List[TranscriptionSegment],
        language: str,
        confidence: float,
        duration: float
    ) -> TranscriptionResult:
        """Create a complete transcription result"""
        word_count = sum(len(segment.words) for segment in segments)
        
        return TranscriptionResult(
            file_id=file_id,
            original_text=text,
            segments=segments,
            language=language,
            confidence=confidence,
            duration=duration,
            word_count=word_count,
            created_at=datetime.now(),
            metadata={}
        )
    
    @staticmethod
    def create_translation_result(
        original_text: str,
        translated_text: str,
        source_lang: str,
        target_lang: str,
        confidence: float,
        segments: List[TranscriptionSegment]
    ) -> TranslationResult:
        """Create a translation result"""
        return TranslationResult(
            original_text=original_text,
            translated_text=translated_text,
            source_language=source_lang,
            target_language=target_lang,
            confidence=confidence,
            segments=segments,
            created_at=datetime.now()
        )
    
    @staticmethod
    def to_dict(transcription_result: TranscriptionResult) -> Dict[str, Any]:
        """Convert transcription result to dictionary for JSON serialization"""
        return {
            'file_id': transcription_result.file_id,
            'original_text': transcription_result.original_text,
            'segments': [
                {
                    'id': seg.id,
                    'start_time': seg.start_time,
                    'end_time': seg.end_time,
                    'text': seg.text,
                    'words': [
                        {
                            'word': word.word,
                            'start_time': word.start_time,
                            'end_time': word.end_time,
                            'confidence': word.confidence,
                            'language': word.language
                        } for word in seg.words
                    ],
                    'confidence': seg.confidence,
                    'language': seg.language
                } for seg in transcription_result.segments
            ],
            'language': transcription_result.language,
            'confidence': transcription_result.confidence,
            'duration': transcription_result.duration,
            'word_count': transcription_result.word_count,
            'created_at': transcription_result.created_at.isoformat(),
            'metadata': transcription_result.metadata
        } 