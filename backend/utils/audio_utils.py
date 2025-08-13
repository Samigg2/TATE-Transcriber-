import librosa
import numpy as np
from pydub import AudioSegment
from pydub.utils import make_chunks
import os
from config import Config

def load_audio(filepath):
    """Load audio file and return audio data and sample rate."""
    try:
        # Load audio with librosa
        audio, sr = librosa.load(filepath, sr=Config.SAMPLE_RATE)
        return audio, sr
    except Exception as e:
        print(f"Error loading audio file {filepath}: {e}")
        return None, None

def get_audio_duration(filepath):
    """Get the duration of an audio file in seconds."""
    try:
        audio = AudioSegment.from_file(filepath)
        return len(audio) / 1000.0  # Convert milliseconds to seconds
    except Exception as e:
        print(f"Error getting audio duration for {filepath}: {e}")
        return None

def split_audio_into_chunks(filepath, chunk_duration=Config.CHUNK_DURATION):
    """Split audio file into chunks for better processing."""
    try:
        audio = AudioSegment.from_file(filepath)
        chunks = make_chunks(audio, chunk_duration * 1000)  # Convert to milliseconds
        
        chunk_files = []
        for i, chunk in enumerate(chunks):
            chunk_filename = f"{os.path.splitext(os.path.basename(filepath))[0]}_chunk_{i}.wav"
            chunk_filepath = os.path.join(Config.UPLOAD_FOLDER, chunk_filename)
            chunk.export(chunk_filepath, format="wav")
            chunk_files.append(chunk_filepath)
        
        return chunk_files
    except Exception as e:
        print(f"Error splitting audio file {filepath}: {e}")
        return []

def normalize_audio(audio_data):
    """Normalize audio data to improve transcription quality."""
    try:
        # Normalize to [-1, 1] range
        normalized = librosa.util.normalize(audio_data)
        return normalized
    except Exception as e:
        print(f"Error normalizing audio: {e}")
        return audio_data

def detect_language_from_filename(filename):
    """Simple language detection based on filename or content hints."""
    filename_lower = filename.lower()
    
    # You can add more sophisticated language detection here
    # For now, we'll rely on Whisper's auto-detection
    return None

def cleanup_chunk_files(chunk_files):
    """Clean up temporary chunk files."""
    for chunk_file in chunk_files:
        try:
            if os.path.exists(chunk_file):
                os.remove(chunk_file)
        except Exception as e:
            print(f"Error cleaning up chunk file {chunk_file}: {e}")

def get_audio_metadata(filepath):
    """Get metadata about an audio file."""
    try:
        audio = AudioSegment.from_file(filepath)
        return {
            'duration': len(audio) / 1000.0,
            'channels': audio.channels,
            'sample_width': audio.sample_width,
            'frame_rate': audio.frame_rate,
            'file_size': os.path.getsize(filepath)
        }
    except Exception as e:
        print(f"Error getting audio metadata for {filepath}: {e}")
        return None 