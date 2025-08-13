# Transcriber - Tigrinya & Amharic Transcription Tool

A professional transcription and translation application for Tigrinya and Amharic languages, built with Vue.js frontend and Python Flask backend. Features Whisper AI for accurate transcription and Google Translate for translation.

## 🚀 Features

- **Audio Transcription**: Upload audio files and get accurate transcriptions using Whisper AI
- **Multi-language Support**: Tigrinya, Amharic, and English
- **Interactive Editor**: Edit transcriptions with word-level highlighting and audio sync
- **Translation**: Translate between supported languages
- **Local Processing**: All processing happens locally - no data sent to cloud
- **Modern UI**: Beautiful, responsive interface inspired by Otter.ai

## 🛠️ Technology Stack

### Backend
- **Python Flask** - Web framework
- **Whisper AI** - Speech recognition
- **Google Translate** - Translation service
- **Pydub** - Audio processing
- **FFmpeg** - Audio format conversion

### Frontend
- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Build tool and dev server
- **Pinia** - State management
- **Vue Router** - Client-side routing
- **Axios** - HTTP client

## 📋 Prerequisites

Before running the application, ensure you have:

- **Python 3.8+** - [Download here](https://python.org)
- **Node.js 16+** - [Download here](https://nodejs.org)
- **FFmpeg** - Required for audio processing
  - Windows: Download from [ffmpeg.org](https://ffmpeg.org/download.html)
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt install ffmpeg`

## ⚡ Quick Start

### Option 1: Automated Setup (Recommended)

#### Windows
```bash
# Run the setup script
scripts\setup.bat
```

#### macOS/Linux
```bash
# Make script executable and run
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### Option 2: Manual Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd transcriber
   ```

2. **Backend Setup**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate (Windows)
   venv\Scripts\activate
   
   # Activate (macOS/Linux)
   source venv/bin/activate
   
   # Install dependencies
   cd backend
   pip install -r requirements.txt
   cd ..
   ```

3. **Frontend Setup**
   ```bash
   # Install dependencies
   npm install
   cd frontend
   npm install
   cd ..
   ```

4. **Environment Setup**
   ```bash
   # Create environment file
   echo "FLASK_ENV=development" > backend/.env
   echo "FLASK_DEBUG=True" >> backend/.env
   echo "UPLOAD_FOLDER=uploads" >> backend/.env
   echo "MAX_CONTENT_LENGTH=104857600" >> backend/.env
   echo "WHISPER_MODEL=base" >> backend/.env
   ```

## 🏃‍♂️ Running the Application

### Start Both Services
```bash
# From project root
npm run dev
```

This starts:
- **Backend**: http://localhost:5000
- **Frontend**: http://localhost:5173

### Start Services Separately

#### Backend Only
```bash
cd backend
python app.py
```

#### Frontend Only
```bash
cd frontend
npm run dev
```

## 📖 Usage

1. **Open the application** at http://localhost:5173
2. **Upload an audio file** (MP3, WAV, M4A, FLAC, OGG, AAC)
3. **Select the source language** (Tigrinya, Amharic, or Auto-detect)
4. **Get transcription** with word-level timing
5. **Edit the transcription** with audio playback sync
6. **Translate to English** if needed

## 🏗️ Project Structure

```
transcriber/
├── backend/                 # Python Flask API
│   ├── api/                # API routes
│   ├── services/           # Business logic
│   ├── utils/              # Utility functions
│   ├── models/             # Data models
│   └── uploads/            # Audio file storage
├── frontend/               # Vue.js frontend
│   ├── src/
│   │   ├── components/     # Vue components
│   │   ├── views/          # Page components
│   │   ├── services/       # API services
│   │   ├── stores/         # State management
│   │   └── assets/         # Static assets
│   └── public/             # Public files
├── docs/                   # Documentation
└── scripts/                # Setup scripts
```

## 🔧 Configuration

### Backend Configuration
Edit `backend/.env`:
```env
FLASK_ENV=development
FLASK_DEBUG=True
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=104857600
WHISPER_MODEL=base
```

### Whisper Models
Available models (in order of speed/accuracy):
- `tiny` - Fastest, least accurate
- `base` - Good balance (default)
- `small` - Better accuracy
- `medium` - High accuracy
- `large` - Best accuracy, slowest

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Check what's using the port
   netstat -ano | findstr :5000  # Windows
   lsof -i :5000                 # macOS/Linux
   ```

2. **FFmpeg not found**
   ```bash
   # Verify installation
   ffmpeg -version
   ```

3. **Whisper model download issues**
   ```bash
   # Manual download
   python -c "import whisper; whisper.load_model('base')"
   ```

4. **Python dependencies issues**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

### Performance Tips

- **For large files**: Use SSD storage, increase RAM
- **For better accuracy**: Use high-quality audio, clear speech
- **For faster processing**: Use smaller Whisper model

## 📝 API Endpoints

- `POST /api/upload` - Upload audio file
- `POST /api/transcribe` - Transcribe audio
- `POST /api/translate` - Translate text
- `GET /api/status` - API status
- `GET /api/languages` - Supported languages

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for personal use. Please respect the licenses of included libraries:
- [Whisper](https://github.com/openai/whisper) - MIT License
- [Vue.js](https://vuejs.org/) - MIT License
- [Flask](https://flask.palletsprojects.com/) - BSD License

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Review console logs
3. Check browser developer tools
4. Verify all dependencies are installed

## 🎯 Roadmap

- [ ] Real-time transcription
- [ ] Multiple audio format support
- [ ] Export to various formats
- [ ] User authentication
- [ ] Cloud storage integration
- [ ] Mobile app

---

**Built with ❤️ for the Tigrinya and Amharic communities** 