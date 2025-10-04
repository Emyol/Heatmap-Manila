# 🚀 Manila Heat Index Analyzer - Deployment & Running Guide

## Complete Guide for NASA Space Hackathon 2025

This guide will help you run the Manila Heat Index Analyzer on your local machine for demonstration and development.

---

## 📋 Prerequisites

Before you start, make sure you have these installed:

### Required Software:

- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Node.js 16+** - [Download here](https://nodejs.org/)
- **Git** (optional) - [Download here](https://git-scm.com/)

### Verify Installation:

Open PowerShell or Command Prompt and run:

```powershell
python --version    # Should show Python 3.8 or higher
node --version      # Should show v16 or higher
npm --version       # Should show 8.0 or higher
```

---

## 🎯 Quick Start (Easiest Method)

### Option 1: Using Batch Files (Windows)

1. **Open TWO separate PowerShell/Command Prompt windows**

2. **In Terminal 1 - Start Backend:**

   ```powershell
   cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app
   .\start-backend.bat
   ```

3. **In Terminal 2 - Start Frontend:**

   ```powershell
   cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app
   .\start-frontend.bat
   ```

4. **Access the Application:**
   - Frontend: Open browser to `http://localhost:3000`
   - Backend API: `http://localhost:5000`

---

## 🛠️ Manual Setup (Step-by-Step)

If the batch files don't work, follow these detailed steps:

### Step 1: Backend Setup

1. **Open PowerShell/Terminal** and navigate to backend directory:

   ```powershell
   cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\backend
   ```

2. **Create a Python virtual environment:**

   ```powershell
   python -m venv venv
   ```

3. **Activate the virtual environment:**

   **Windows PowerShell:**

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   **Windows Command Prompt:**

   ```cmd
   venv\Scripts\activate.bat
   ```

   **If you get a script execution error:**

   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. **Install Python dependencies:**

   ```powershell
   pip install flask flask-cors requests pandas numpy scikit-learn
   ```

   Or use requirements.txt if available:

   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the Flask backend:**

   ```powershell
   python app.py
   ```

   **You should see:**

   ```
   * Serving Flask app 'app'
   * Debug mode: on
   * Running on http://127.0.0.1:5000
   ```

### Step 2: Frontend Setup

1. **Open a NEW PowerShell/Terminal window** (keep backend running)

2. **Navigate to frontend directory:**

   ```powershell
   cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\frontend
   ```

3. **Install Node.js dependencies:**

   ```powershell
   npm install
   ```

   This may take 2-5 minutes. You should see:

   ```
   added 1611 packages
   ```

4. **Start the React development server:**

   ```powershell
   npm start
   ```

   **You should see:**

   ```
   Compiled successfully!

   You can now view manila-heat-index-frontend in the browser.

     Local:            http://localhost:3000
   ```

5. **Your browser should automatically open to `http://localhost:3000`**

---

## 🌐 Using the Application

### Main Features:

1. **Dashboard** (`/`)

   - Real-time heat statistics
   - Quick overview of settlements
   - Current temperature and risk levels

2. **Heat Map** (`/map`)

   - Interactive Leaflet map
   - Temperature overlays
   - Settlement markers

3. **Settlements** (`/settlements`)

   - List of 6 major informal settlements
   - Vulnerability scores
   - Population data

4. **Predictions** (`/predictions`)

   - Select a settlement from dropdown
   - Choose forecast days (3, 7, or 14)
   - Click "Generate Predictions"
   - View ML-powered heat risk forecasts
   - See mitigation recommendations

5. **Analytics** (`/analytics`)

   - Historical trends
   - Risk distribution
   - Data visualizations

6. **About** (`/about`)
   - Project information
   - NASA data sources
   - Technology stack

---

## 🔍 Troubleshooting

### Backend Issues:

**Problem: "python: command not found"**

- Solution: Make sure Python is installed and added to PATH
- Try: `py` or `python3` instead of `python`

**Problem: "Module not found" errors**

- Solution: Make sure virtual environment is activated (you should see `(venv)` in prompt)
- Reinstall dependencies: `pip install flask flask-cors requests pandas numpy scikit-learn`

**Problem: "Port 5000 is already in use"**

- Solution: Kill the process using port 5000
  ```powershell
  netstat -ano | findstr :5000
  taskkill /PID <process_id> /F
  ```

**Problem: Virtual environment won't activate**

- Solution: Run as Administrator or change execution policy:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

### Frontend Issues:

**Problem: "npm: command not found"**

- Solution: Install Node.js from nodejs.org and restart terminal

**Problem: "Missing script: start"**

- Solution: Delete node_modules and reinstall:
  ```powershell
  Remove-Item -Recurse -Force node_modules
  Remove-Item package-lock.json
  npm install
  ```

**Problem: Compilation errors about missing modules**

- Solution: Clear cache and reinstall:
  ```powershell
  npm cache clean --force
  npm install
  ```

**Problem: "Port 3000 is already in use"**

- Solution:
  - Option 1: Kill process on port 3000
  - Option 2: Use different port: `set PORT=3001 && npm start`

### API Connection Issues:

**Problem: Frontend can't connect to backend**

- Check: Backend is running on port 5000
- Check: No firewall blocking localhost connections
- Check: Browser console for CORS errors
- Solution: Restart both servers

---

## 🎬 Demo for Hackathon Presentation

### Before the Presentation:

1. **Start both servers** (backend and frontend)
2. **Test all features** to ensure they work
3. **Open browser to Dashboard** (`http://localhost:3000`)
4. **Open Developer Console** (F12) to show technical depth if needed

### During the Presentation:

1. **Show Dashboard** - Real-time heat monitoring
2. **Navigate to Heat Map** - Interactive visualization
3. **Go to Settlements** - Show vulnerable areas
4. **Demo Predictions**:
   - Select "Tondo" (high vulnerability)
   - Choose 7 days forecast
   - Click "Generate Predictions"
   - Explain ML model outputs
   - Show recommendations
5. **Visit Analytics** - Data insights and trends
6. **Explain About page** - NASA data integration

### Key Talking Points:

✅ Uses **NASA MODIS Land Surface Temperature** satellite data  
✅ **Machine Learning** for predictive analytics (Random Forest, Gradient Boosting)  
✅ Focuses on **vulnerable informal settlements** in Manila  
✅ Provides **actionable recommendations** for heat mitigation  
✅ **Real-time monitoring** with 3-hour data latency  
✅ **Scalable architecture** - can be expanded to other cities

---

## 📊 API Endpoints (for Testing)

You can test these endpoints in your browser or with curl:

```bash
# Health check
http://localhost:5000/api/health

# Get settlements
http://localhost:5000/api/settlements

# Get heat data
http://localhost:5000/api/heat-data

# Get heatmap data
http://localhost:5000/api/heatmap

# Get predictions (replace settlement_id)
http://localhost:5000/api/predictions?settlement_id=tondo&days=7

# Get analytics
http://localhost:5000/api/analytics?range=30d
```

---

## 🛑 Stopping the Application

1. **Stop Backend:**

   - Press `Ctrl + C` in the backend terminal
   - Wait for graceful shutdown

2. **Stop Frontend:**
   - Press `Ctrl + C` in the frontend terminal
   - Confirm with `Y` if prompted

---

## 💾 Project Structure

```
manila-heat-index-app/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── api/
│   │   ├── nasa_data.py    # NASA data fetcher
│   │   ├── heat_index.py   # Heat calculations
│   │   └── ml_predictions.py # ML models
│   ├── models/
│   │   └── settlements.py  # Settlement data
│   └── venv/               # Virtual environment
│
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React app
│   │   └── components/     # React components
│   ├── public/             # Static files
│   ├── package.json        # Dependencies
│   └── node_modules/       # Installed packages
│
├── start-backend.bat       # Windows backend starter
├── start-frontend.bat      # Windows frontend starter
└── README.md              # Project documentation
```

---

## 🔐 Security Notes

**Important:** This is a development build for demonstration purposes.

For production deployment:

- Use environment variables for sensitive data
- Add authentication/authorization
- Use production WSGI server (Gunicorn, uWSGI)
- Build optimized React production build
- Set up proper CORS policies
- Use HTTPS
- Implement rate limiting

---

## 🆘 Still Having Issues?

### Quick Diagnostic:

1. **Check Python is installed:**

   ```powershell
   python --version
   ```

2. **Check Node.js is installed:**

   ```powershell
   node --version
   npm --version
   ```

3. **Check ports are available:**

   ```powershell
   netstat -ano | findstr :5000
   netstat -ano | findstr :3000
   ```

4. **Check files exist:**
   ```powershell
   ls backend/app.py
   ls frontend/package.json
   ```

### Common Quick Fixes:

```powershell
# Restart everything fresh
# Terminal 1 - Backend:
cd backend
python app.py

# Terminal 2 - Frontend:
cd frontend
npm start
```

---

## 📞 Need Help?

- Check the README.md for project overview
- Look at API_DOCUMENTATION.md for API details
- Review code comments in source files
- Check browser console (F12) for errors
- Check terminal output for error messages

---

## 🎉 Success Indicators

You know it's working when:

✅ Backend shows: "Running on http://127.0.0.1:5000"  
✅ Frontend shows: "Compiled successfully!"  
✅ Browser opens to http://localhost:3000  
✅ You see the Dashboard with the Manila Heat Index Analyzer title  
✅ No error messages in browser console  
✅ Navigation works between pages

---

**Good luck with your NASA Space Hackathon presentation! 🚀🛰️**

_Built with ❤️ for climate resilience in Manila informal settlements_
