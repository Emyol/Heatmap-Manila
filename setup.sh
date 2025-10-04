#!/bin/bash

# Manila Heat Index App - Development Startup Script
# Run this script to start both backend and frontend in development mode

echo "Starting Manila Heat Index Analyzer..."
echo "NASA Space Hackathon 2025"
echo "================================"

# Check if we're in the right directory
if [ ! -f "README.md" ]; then
    echo "Error: Please run this script from the project root directory"
    exit 1
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check dependencies
echo "Checking dependencies..."

if ! command_exists python; then
    echo "Error: Python is not installed or not in PATH"
    exit 1
fi

if ! command_exists npm; then
    echo "Error: Node.js/npm is not installed or not in PATH"
    exit 1
fi

echo "✓ Python found"
echo "✓ Node.js/npm found"

# Setup backend
echo ""
echo "Setting up backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]] || [[ "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "✓ Backend setup complete"

# Setup frontend
echo ""
echo "Setting up frontend..."
cd ../frontend

# Install Node dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

echo "✓ Frontend setup complete"

# Instructions for running
echo ""
echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "To start the application:"
echo ""
echo "1. Backend (Terminal 1):"
echo "   cd backend"
echo "   source venv/bin/activate  # (venv\\Scripts\\activate on Windows)"
echo "   python app.py"
echo ""
echo "2. Frontend (Terminal 2):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "3. Open http://localhost:3000 in your browser"
echo ""
echo "API will be available at http://localhost:5000"
echo ""
echo "Happy hacking! 🚀"