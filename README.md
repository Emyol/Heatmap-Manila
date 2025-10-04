# Manila Heat Index Analyzer

## NASA Space Hackathon Project

A web application that analyzes heat index patterns in informal settlements in Manila City, Philippines using NASA satellite data and machine learning for heat risk prediction and mitigation recommendations.

### 🌡️ Project Overview

This project uses NASA's MODIS Land Surface Temperature (LST) data from the Worldview platform to create interactive heatmaps focusing on informal settlements in Manila. The application provides:

- **Real-time Heat Index Visualization**: Interactive heatmaps showing temperature patterns
- **Machine Learning Insights**: Predictive models for heat risk assessment
- **Targeted Analysis**: Focus on vulnerable informal settlement areas
- **Actionable Recommendations**: ML-generated suggestions for heat mitigation

### 🛰️ Data Sources

- **NASA Worldview**: MODIS Land Surface Temperature (MOD11/MYD11)
- **LANCE Near Real-Time Data**: 3-hour latency satellite observations
- **Informal Settlement Coordinates**: Focus areas in Manila City

### 🏗️ Project Structure

```
manila-heat-index-app/
├── backend/           # Flask API server
│   ├── app.py        # Main Flask application
│   ├── models/       # ML models and data processing
│   ├── api/          # API endpoints
│   └── data/         # Data acquisition and processing
├── frontend/         # React web application
│   ├── src/          # React components and logic
│   ├── public/       # Static assets
│   └── package.json  # Frontend dependencies
└── requirements.txt  # Python dependencies
```

### 🚀 Quick Start

**📖 For detailed step-by-step instructions, see [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)**

#### Option 1: Use the Start Scripts (Easiest)

Open **TWO separate terminal windows**:

**Terminal 1 - Backend:**

```bash
cd backend
python app.py
```

**Terminal 2 - Frontend:**

```bash
cd frontend
npm install  # Only needed first time
npm start
```

#### Option 2: Quick Commands

**Windows PowerShell:**

```powershell
# Terminal 1 - Backend
cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\backend
python app.py

# Terminal 2 - Frontend
cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\frontend
npm start
```

#### Access the Application

- **Frontend:** http://localhost:3000 ← Open this in your browser
- **Backend API:** http://localhost:5000

#### Troubleshooting

If you get errors, see the **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** for detailed solutions.

**Quick fixes:**

- Make sure Python 3.8+ is installed (`python --version`)
- Make sure Node.js 16+ is installed (`node --version`)
- Backend not starting? Try: `pip install flask flask-cors requests pandas numpy scikit-learn`
- Frontend errors? Try: `rm -rf node_modules; npm install`

### 📊 Features

1. **Interactive Heat Index Maps**: Leaflet.js powered visualizations
2. **Historical Data Analysis**: Trend analysis and pattern recognition
3. **ML-Powered Predictions**: Risk assessment for vulnerable areas
4. **Settlement-Focused Views**: Prioritized data for informal communities
5. **Mitigation Recommendations**: AI-generated suggestions for heat management

### 🎯 Hackathon Goals

- Demonstrate effective use of NASA satellite data for urban planning
- Provide actionable insights for vulnerable communities
- Showcase machine learning applications in climate adaptation
- Create a scalable platform for heat index monitoring

### 🔧 Technologies Used

- **Backend**: Python, Flask, Pandas, NumPy, Scikit-learn
- **Frontend**: React, Leaflet.js, Chart.js
- **Data**: NASA MODIS LST, LANCE NRT data
- **ML**: Heat prediction models, clustering analysis
- **APIs**: NASA Earthdata, custom data processing

---

Built for NASA Space Hackathon 2025 🚀

```

```
