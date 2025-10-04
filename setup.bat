@echo off
REM Manila Heat Index App - Windows Development Startup Script
REM Run this script to start both backend and frontend in development mode

echo Starting Manila Heat Index Analyzer...
echo NASA Space Hackathon 2025
echo ================================

REM Check if we're in the right directory
if not exist README.md (
    echo Error: Please run this script from the project root directory
    pause
    exit /b 1
)

REM Check dependencies
echo Checking dependencies...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Node.js/npm is not installed or not in PATH
    pause
    exit /b 1
)

echo ✓ Python found
echo ✓ Node.js/npm found

REM Setup backend
echo.
echo Setting up backend...
cd backend

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

echo ✓ Backend setup complete

REM Setup frontend
echo.
echo Setting up frontend...
cd ..\frontend

REM Install Node dependencies if node_modules doesn't exist
if not exist node_modules (
    echo Installing Node.js dependencies...
    npm install
)

echo ✓ Frontend setup complete

REM Instructions for running
echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo To start the application:
echo.
echo 1. Backend (Terminal 1):
echo    cd backend
echo    venv\Scripts\activate
echo    python app.py
echo.
echo 2. Frontend (Terminal 2):
echo    cd frontend
echo    npm start
echo.
echo 3. Open http://localhost:3000 in your browser
echo.
echo API will be available at http://localhost:5000
echo.
echo Happy hacking! 🚀
pause