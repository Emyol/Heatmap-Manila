# Quick Start Scripts for Manila Heat Index App

## Backend Setup

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

## Frontend Setup

cd frontend
npm install
npm start

## Full Development Setup

# Run this from the project root directory

# Terminal 1 - Backend

cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && python app.py

# Terminal 2 - Frontend (in new terminal)

cd frontend && npm install && npm start

## Production Build

cd frontend
npm run build

## Environment Variables (optional)

# Create .env file in backend/ directory:

# NASA_API_KEY=your_nasa_api_key

# FLASK_ENV=development
