# 🎯 Quick Reference Card - Manila Heat Index Analyzer

## Start Application (2 Terminals)

### Terminal 1 - Backend:

```powershell
cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\backend
python app.py
```

✅ Should see: `Running on http://127.0.0.1:5000`

### Terminal 2 - Frontend:

```powershell
cd C:\Users\Miel\Desktop\NASAHACKATHON\manila-heat-index-app\frontend
npm start
```

✅ Should see: `Compiled successfully!` and browser opens to http://localhost:3000

---

## Stop Application

Both terminals: Press `Ctrl + C`

---

## Common Issues & Fixes

| Problem                    | Solution                                                               |
| -------------------------- | ---------------------------------------------------------------------- |
| Python not found           | Install Python 3.8+ from python.org                                    |
| npm not found              | Install Node.js 16+ from nodejs.org                                    |
| Port 5000 in use           | `netstat -ano \| findstr :5000` then `taskkill /PID <id> /F`           |
| Port 3000 in use           | `netstat -ano \| findstr :3000` then `taskkill /PID <id> /F`           |
| Module not found (Python)  | `pip install flask flask-cors requests pandas numpy scikit-learn`      |
| Module not found (Node)    | Delete `node_modules` folder, run `npm install`                        |
| Virtual env won't activate | `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |

---

## URLs

- **Application:** http://localhost:3000
- **API:** http://localhost:5000
- **Health Check:** http://localhost:5000/api/health

---

## Demo Flow (5 minutes)

1. **Dashboard** - Show real-time stats
2. **Heat Map** - Interactive Manila map
3. **Settlements** - List of 6 vulnerable areas
4. **Predictions** - Select "Tondo", 7 days, Generate
5. **Analytics** - Charts and insights

---

## Key Talking Points

✅ NASA MODIS satellite data  
✅ Machine Learning (Random Forest, Gradient Boosting)  
✅ Vulnerable informal settlements focus  
✅ Actionable heat mitigation recommendations  
✅ Real-time monitoring (3-hour latency)  
✅ Scalable to other cities

---

## Tech Stack

**Backend:** Python, Flask, Pandas, NumPy, Scikit-learn  
**Frontend:** React, Leaflet.js, Bootstrap, Chart.js  
**Data:** NASA Worldview MODIS LST, LANCE NRT

---

## File Locations

- Backend API: `backend/app.py`
- ML Models: `backend/api/ml_predictions.py`
- NASA Data: `backend/api/nasa_data.py`
- Frontend App: `frontend/src/App.js`
- Components: `frontend/src/components/`

---

## API Endpoints

```
GET /api/health          - Health check
GET /api/settlements     - Settlement list
GET /api/heat-data       - Current heat data
GET /api/heatmap         - Map data
GET /api/predictions     - ML predictions
GET /api/analytics       - Analytics data
```

---

## Emergency Reset

```powershell
# Kill all processes
taskkill /F /IM python.exe
taskkill /F /IM node.exe

# Restart fresh
cd backend && python app.py
cd frontend && npm start
```

---

**For detailed guide, see DEPLOYMENT_GUIDE.md**
