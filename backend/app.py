from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from config import Config
from api.routes import api_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS for frontend
    CORS(app, origins=["http://localhost:3000", "http://localhost:5173"])
    
    # Register API blueprint
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Create uploads directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    @app.route('/')
    def health_check():
        return jsonify({
            'status': 'healthy',
            'message': 'Transcriber API is running',
            'version': '1.0.0'
        })
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    ) 