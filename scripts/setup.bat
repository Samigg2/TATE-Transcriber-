@echo off
setlocal enabledelayedexpansion

echo Starting Transcriber Setup...
echo ================================

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)
echo Python found!

echo Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js 16+ from https://nodejs.org
    pause
    exit /b 1
)
echo Node.js found!

echo Checking npm installation...
npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: npm is not installed
    pause
    exit /b 1
)
echo npm found!

echo All prerequisites are installed!

echo Creating Python virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo Installing Python dependencies...
cd backend
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
cd ..

echo Installing Node.js dependencies...
npm install
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Node.js dependencies
    pause
    exit /b 1
)

echo Installing frontend dependencies...
cd frontend
npm install
if %errorlevel% neq 0 (
    echo ERROR: Failed to install frontend dependencies
    pause
    exit /b 1
)
cd ..

echo Creating uploads directory...
if not exist "backend\uploads" (
    mkdir backend\uploads
)

echo Creating environment file...
if not exist "backend\.env" (
    echo FLASK_ENV=development > backend\.env
    echo FLASK_DEBUG=True >> backend\.env
    echo UPLOAD_FOLDER=uploads >> backend\.env
    echo MAX_CONTENT_LENGTH=104857600 >> backend\.env
    echo WHISPER_MODEL=base >> backend\.env
)

echo.
echo SUCCESS: Setup completed!
echo.
echo To run the application:
echo 1. Activate virtual environment: venv\Scripts\activate.bat
echo 2. Start the app: npm run dev
echo.
echo The application will be available at:
echo - Frontend: http://localhost:5173
echo - Backend: http://localhost:5000
echo.
pause 