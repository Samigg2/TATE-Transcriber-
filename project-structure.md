# Transcriber Project Structure

```
transcriber/
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── package.json                       # Node.js dependencies
├── .gitignore                         # Git ignore file
├── .env.example                       # Environment variables template
│
├── backend/                           # Python Flask Backend
│   ├── app.py                        # Main Flask application
│   ├── config.py                     # Configuration settings
│   ├── requirements.txt              # Python dependencies
│   ├── .env                          # Environment variables
│   │
│   ├── api/                          # API routes
│   │   ├── __init__.py
│   │   ├── routes.py                 # Main API endpoints
│   │   ├── transcription.py          # Transcription endpoints
│   │   └── translation.py            # Translation endpoints
│   │
│   ├── services/                     # Business logic
│   │   ├── __init__.py
│   │   ├── audio_processor.py        # Audio processing service
│   │   ├── transcription.py          # Whisper transcription service
│   │   └── translation.py            # Google Translate service
│   │
│   ├── utils/                        # Utility functions
│   │   ├── __init__.py
│   │   ├── audio_utils.py            # Audio manipulation utilities
│   │   ├── file_utils.py             # File handling utilities
│   │   └── language_utils.py         # Language detection utilities
│   │
│   ├── models/                       # Data models
│   │   ├── __init__.py
│   │   └── transcription_model.py    # Transcription data models
│   │
│   └── uploads/                      # Temporary audio uploads
│       └── .gitkeep
│
├── frontend/                         # Vue.js Frontend
│   ├── index.html                    # Main HTML file
│   ├── package.json                  # Frontend dependencies
│   ├── vite.config.js               # Vite configuration
│   ├── .env                         # Frontend environment variables
│   │
│   ├── src/                         # Source code
│   │   ├── main.js                  # Vue app entry point
│   │   ├── App.vue                  # Root component
│   │   ├── router.js                # Vue Router configuration
│   │   │
│   │   ├── components/              # Vue components
│   │   │   ├── AudioUploader.vue    # Audio file upload component
│   │   │   ├── AudioPlayer.vue      # Audio playback component
│   │   │   ├── TranscriptionEditor.vue # Transcription editing
│   │   │   ├── TranslationEditor.vue   # Translation editing
│   │   │   ├── WordHighlighter.vue  # Word highlighting component
│   │   │   ├── LanguageSelector.vue # Language selection
│   │   │   └── ProgressBar.vue      # Progress indicator
│   │   │
│   │   ├── views/                   # Page components
│   │   │   ├── Home.vue             # Main dashboard
│   │   │   ├── Transcription.vue    # Transcription page
│   │   │   └── Translation.vue      # Translation page
│   │   │
│   │   ├── services/                # API services
│   │   │   ├── api.js               # API client
│   │   │   ├── transcription.js     # Transcription API calls
│   │   │   └── translation.js       # Translation API calls
│   │   │
│   │   ├── utils/                   # Frontend utilities
│   │   │   ├── audio.js             # Audio processing utilities
│   │   │   ├── file.js              # File handling utilities
│   │   │   └── validation.js        # Form validation
│   │   │
│   │   ├── stores/                  # State management
│   │   │   ├── index.js             # Store configuration
│   │   │   ├── transcription.js     # Transcription state
│   │   │   └── translation.js       # Translation state
│   │   │
│   │   └── assets/                  # Static assets
│   │       ├── styles/              # CSS styles
│   │       │   ├── main.css         # Main styles
│   │       │   ├── components.css   # Component styles
│   │       │   └── variables.css    # CSS variables
│   │       │
│   │       ├── icons/               # Icon files
│   │       └── images/              # Image files
│   │
│   ├── public/                      # Public assets
│   │   ├── favicon.ico
│   │   └── index.html
│   │
│   └── dist/                        # Build output (generated)
│
├── docs/                            # Documentation
│   ├── setup.md                     # Setup instructions
│   ├── api.md                       # API documentation
│   └── usage.md                     # Usage guide
│
└── scripts/                         # Utility scripts
    ├── setup.sh                     # Setup script
    ├── run-dev.sh                   # Development run script
    └── build.sh                     # Build script
```

## Key Features by Component:

### Backend Services:
- **audio_processor.py**: Audio segmentation, format conversion
- **transcription.py**: Whisper integration for Tigrinya/Amharic
- **translation.py**: Google Translate integration

### Frontend Components:
- **AudioUploader.vue**: Drag & drop file upload
- **AudioPlayer.vue**: Audio playback with controls
- **TranscriptionEditor.vue**: Editable transcription with word highlighting
- **TranslationEditor.vue**: Editable translation with sync
- **WordHighlighter.vue**: Word-level highlighting and timing

### API Endpoints:
- `POST /api/upload` - Audio file upload
- `POST /api/transcribe` - Transcription with Whisper
- `POST /api/translate` - Translation with Google Translate
- `GET /api/status` - Processing status

### Technologies Used:
- **Backend**: Python Flask, Whisper, googletrans, pydub
- **Frontend**: Vue.js 3, Vite, Pinia (state management)
- **Audio**: Web Audio API, AudioContext
- **Styling**: CSS3 with modern design patterns 