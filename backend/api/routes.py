from flask import Blueprint, request, jsonify, current_app
import os
from werkzeug.utils import secure_filename
from services.transcription import TranscriptionService
from services.translation import TranslationService
from services.audio_processor import AudioProcessor
from utils.file_utils import allowed_file, get_file_extension
import uuid

api_bp = Blueprint('api', __name__)

# Initialize services
transcription_service = TranscriptionService()
translation_service = TranslationService()
audio_processor = AudioProcessor()

@api_bp.route('/upload', methods=['POST'])
def upload_audio():
    """Upload audio file for processing"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only audio files are allowed.'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        extension = get_file_extension(file.filename)
        filename = f"{file_id}.{extension}"
        
        # Save file
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'filename': filename,
            'message': 'File uploaded successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/transcribe', methods=['POST'])
def transcribe_audio():
    """Transcribe audio file using Whisper"""
    try:
        data = request.get_json()
        file_id = data.get('file_id')
        language = data.get('language', 'auto')  # tigrinya, amharic, auto
        
        if not file_id:
            return jsonify({'error': 'File ID is required'}), 400
        
        # Find the audio file
        upload_folder = current_app.config['UPLOAD_FOLDER']
        audio_file = None
        for filename in os.listdir(upload_folder):
            if filename.startswith(file_id):
                audio_file = os.path.join(upload_folder, filename)
                break
        
        if not audio_file:
            return jsonify({'error': 'Audio file not found'}), 404
        
        # Process audio (segment if needed)
        processed_audio = audio_processor.process_audio(audio_file)
        
        # Transcribe
        transcription_result = transcription_service.transcribe(
            audio_file=processed_audio,
            language=language
        )
        
        return jsonify({
            'success': True,
            'transcription': transcription_result['text'],
            'segments': transcription_result['segments'],
            'language': transcription_result['language'],
            'confidence': transcription_result['confidence']
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/translate', methods=['POST'])
def translate_text():
    """Translate transcribed text to English"""
    try:
        data = request.get_json()
        text = data.get('text')
        source_language = data.get('source_language', 'auto')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Translate
        translation_result = translation_service.translate(
            text=text,
            source_language=source_language,
            target_language='en'
        )
        
        return jsonify({
            'success': True,
            'translation': translation_result['translated_text'],
            'source_language': translation_result['source_language'],
            'target_language': translation_result['target_language']
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/status', methods=['GET'])
def get_status():
    """Get API status and supported languages"""
    return jsonify({
        'status': 'running',
        'supported_languages': {
            'transcription': ['tigrinya', 'amharic', 'auto'],
            'translation': ['tigrinya', 'amharic', 'en']
        },
        'features': [
            'audio_upload',
            'transcription',
            'translation',
            'word_level_timing'
        ]
    }), 200

@api_bp.route('/languages', methods=['GET'])
def get_languages():
    """Get supported languages for transcription and translation"""
    return jsonify({
        'transcription_languages': [
            {'code': 'ti', 'name': 'Tigrinya'},
            {'code': 'am', 'name': 'Amharic'},
            {'code': 'auto', 'name': 'Auto-detect'}
        ],
        'translation_languages': [
            {'code': 'ti', 'name': 'Tigrinya'},
            {'code': 'am', 'name': 'Amharic'},
            {'code': 'en', 'name': 'English'}
        ]
    }), 200 