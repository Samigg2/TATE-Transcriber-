# Setup Instructions

## Prerequisites

Before running the application, make sure you have the following installed:

### Required Software
1. **Python 3.8+** - Download from [python.org](https://python.org)
2. **Node.js 16+** - Download from [nodejs.org](https://nodejs.org)
3. **Git** - Download from [git-scm.com](https://git-scm.com)

### System Requirements
- **RAM**: Minimum 4GB (8GB recommended for large audio files)
- **Storage**: At least 2GB free space
- **OS**: Windows 10+, macOS 10.14+, or Linux

## Installation Steps

### 1. Clone the Repository
```bash
git clone <repository-url>
cd transcriber
```

### 2. Backend Setup (Python)

#### Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

#### Install Additional Dependencies
```bash
# Install FFmpeg (required for audio processing)
# Windows: Download from https://ffmpeg.org/download.html
# macOS: brew install ffmpeg
# Ubuntu/Debian: sudo apt install ffmpeg
```

### 3. Frontend Setup (Node.js)

#### Install Node.js Dependencies
```bash
# From project root
npm install
cd frontend
npm install
```

### 4. Environment Configuration

#### Create Environment Files
```bash
# Backend environment
cp backend/.env.example backend/.env

# Frontend environment (if needed)
cp frontend/.env.example frontend/.env
```

#### Configure Backend Environment
Edit `backend/.env`:
```env
FLASK_ENV=development
FLASK_DEBUG=True
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=104857600
WHISPER_MODEL=base
```

## Running the Application

### Option 1: Run Both Services (Recommended)
```bash
# From project root
npm run dev
```

This will start both:
- Backend server on http://localhost:5000
- Frontend server on http://localhost:5173

### Option 2: Run Services Separately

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

### Option 3: Production Build
```bash
# Build frontend
cd frontend
npm run build

# Run backend only (serves built frontend)
cd ../backend
python app.py
```

## First Run Setup

### 1. Download Whisper Model
On first run, the application will automatically download the Whisper model (~1GB). This may take a few minutes depending on your internet connection.

### 2. Test the Application
1. Open http://localhost:5173 in your browser
2. Navigate to the Transcription page
3. Upload a test audio file
4. Verify transcription works

## Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Check what's using the port
# Windows
netstat -ano | findstr :5000
netstat -ano | findstr :5173

# macOS/Linux
lsof -i :5000
lsof -i :5173
```

#### 2. Python Dependencies Issues
```bash
# Upgrade pip
pip install --upgrade pip

# Clear cache and reinstall
pip cache purge
pip install -r requirements.txt --force-reinstall
```

#### 3. Node.js Dependencies Issues
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

#### 4. FFmpeg Not Found
```bash
# Verify FFmpeg installation
ffmpeg -version

# If not found, install:
# Windows: Add to PATH or use chocolatey: choco install ffmpeg
# macOS: brew install ffmpeg
# Ubuntu: sudo apt install ffmpeg
```

#### 5. Whisper Model Download Issues
```bash
# Manual download (if automatic fails)
python -c "import whisper; whisper.load_model('base')"
```

### Performance Optimization

#### For Large Audio Files
1. Increase system RAM
2. Use SSD storage
3. Close other applications
4. Consider using smaller Whisper model for faster processing

#### For Better Accuracy
1. Use high-quality audio files
2. Ensure clear speech
3. Minimize background noise
4. Use appropriate language selection

## Development

### Project Structure
```
transcriber/
├── backend/          # Python Flask API
├── frontend/         # Vue.js frontend
├── docs/            # Documentation
└── scripts/         # Utility scripts
```

### Adding New Features
1. Backend: Add routes in `backend/api/routes.py`
2. Frontend: Add components in `frontend/src/components/`
3. Update documentation in `docs/`

### Testing
```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm run test
```

## Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the logs in the console
3. Check the browser developer tools for frontend issues
4. Verify all dependencies are properly installed

## License

This project is for personal use. Please respect the licenses of the included libraries (Whisper, Vue.js, etc.). 