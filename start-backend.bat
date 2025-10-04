@echo off
echo Starting Manila Heat Index Analyzer Backend...
cd backend
call venv\Scripts\activate.bat
python app.py
pause