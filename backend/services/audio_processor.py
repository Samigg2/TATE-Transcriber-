import os
import tempfile
from typing import List, Dict, Any, Optional
from pydub import AudioSegment
from pydub.silence import split_on_silence
import numpy as np
from utils.audio_utils import get_audio_metadata

class AudioProcessor:
    """Service for processing audio files before transcription"""
    
    def __init__(self):
        self.max_segment_length = 30  # seconds
        self.min_silence_len = 500    # milliseconds
        self.silence_thresh = -40      # dB
        self.keep_silence = 100       # milliseconds
        
    def process_audio(self, audio_file: str) -> str:
        """Process audio file for better transcription"""
        try:
            print(f"Processing audio file: {audio_file}")
            
            # Load audio
            audio = AudioSegment.from_file(audio_file)
            
            # Get audio metadata
            metadata = get_audio_metadata(audio_file)
            duration = metadata.get('duration', 0)
            
            # If audio is short, return as is
            if duration <= self.max_segment_length:
                print("Audio is short enough, no processing needed")
                return audio_file
            
            # Process long audio files
            processed_file = self._process_long_audio(audio, audio_file)
            
            print(f"Audio processing completed: {processed_file}")
            return processed_file
            
        except Exception as e:
            print(f"Error processing audio: {e}")
            # Return original file if processing fails
            return audio_file
    
    def _process_long_audio(self, audio: AudioSegment, original_file: str) -> str:
        """Process long audio files by splitting on silence"""
        try:
            # Split audio on silence
            segments = split_on_silence(
                audio,
                min_silence_len=self.min_silence_len,
                silence_thresh=self.silence_thresh,
                keep_silence=self.keep_silence
            )
            
            if not segments:
                print("No segments found, returning original file")
                return original_file
            
            # Combine segments that are too short
            combined_segments = self._combine_short_segments(segments)
            
            # Create processed audio file
            processed_audio = sum(combined_segments)
            
            # Save to temporary file
            temp_file = self._save_temp_audio(processed_audio, original_file)
            
            return temp_file
            
        except Exception as e:
            print(f"Error processing long audio: {e}")
            return original_file
    
    def _combine_short_segments(self, segments: List[AudioSegment]) -> List[AudioSegment]:
        """Combine segments that are too short"""
        combined = []
        current_segment = segments[0] if segments else AudioSegment.empty()
        
        for segment in segments[1:]:
            # If current segment is too short, combine with next
            if len(current_segment) < (self.max_segment_length * 1000):
                current_segment += segment
            else:
                combined.append(current_segment)
                current_segment = segment
        
        # Add the last segment
        if current_segment:
            combined.append(current_segment)
        
        return combined
    
    def _save_temp_audio(self, audio: AudioSegment, original_file: str) -> str:
        """Save processed audio to temporary file"""
        try:
            # Get original file extension
            ext = os.path.splitext(original_file)[1].lower()
            if not ext:
                ext = '.wav'
            
            # Create temporary file
            temp_fd, temp_path = tempfile.mkstemp(suffix=ext)
            os.close(temp_fd)
            
            # Export audio
            audio.export(temp_path, format=ext[1:])
            
            return temp_path
            
        except Exception as e:
            print(f"Error saving temp audio: {e}")
            return original_file
    
    def normalize_audio(self, audio_file: str) -> str:
        """Normalize audio levels"""
        try:
            audio = AudioSegment.from_file(audio_file)
            
            # Normalize to -20 dB
            normalized_audio = audio.normalize()
            
            # Save normalized audio
            temp_file = self._save_temp_audio(normalized_audio, audio_file)
            
            return temp_file
            
        except Exception as e:
            print(f"Error normalizing audio: {e}")
            return audio_file
    
    def remove_noise(self, audio_file: str) -> str:
        """Basic noise reduction (placeholder for future implementation)"""
        # This is a placeholder for future noise reduction implementation
        # For now, return the original file
        return audio_file
    
    def get_audio_info(self, audio_file: str) -> Dict[str, Any]:
        """Get detailed information about audio file"""
        try:
            metadata = get_audio_metadata(audio_file)
            
            # Load audio for additional analysis
            audio = AudioSegment.from_file(audio_file)
            
            # Calculate RMS (root mean square) for volume analysis
            samples = np.array(audio.get_array_of_samples())
            rms = np.sqrt(np.mean(samples**2))
            
            info = {
                'file_path': audio_file,
                'duration': metadata.get('duration', 0),
                'sample_rate': metadata.get('sample_rate', 0),
                'channels': metadata.get('channels', 0),
                'format': metadata.get('format', ''),
                'file_size': metadata.get('file_size', 0),
                'rms_volume': float(rms),
                'max_volume': float(audio.max_possible_amplitude),
                'needs_processing': metadata.get('duration', 0) > self.max_segment_length
            }
            
            return info
            
        except Exception as e:
            print(f"Error getting audio info: {e}")
            return {}
    
    def cleanup_temp_files(self, temp_files: List[str]):
        """Clean up temporary files"""
        for temp_file in temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
                    print(f"Cleaned up temp file: {temp_file}")
            except Exception as e:
                print(f"Error cleaning up temp file {temp_file}: {e}") 