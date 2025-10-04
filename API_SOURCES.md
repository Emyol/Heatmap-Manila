# 🛰️ APIs and Data Sources Used

## Manila Heat Index Analyzer - NASA Space Hackathon 2025

---

## 📡 NASA APIs and Data Sources

### 1. **NASA GIBS (Global Imagery Browse Services)**
   - **URL:** `https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/`
   - **Purpose:** Primary source for satellite imagery and temperature data
   - **What it provides:** Web Map Tile Service (WMTS) for NASA satellite imagery
   - **Documentation:** https://nasa-gibs.github.io/gibs-api-docs/

### 2. **NASA Worldview API**
   - **URL:** `https://worldview.earthdata.nasa.gov/api/v1/`
   - **Purpose:** Access to NASA Worldview visualization platform
   - **What it provides:** Near real-time imagery and data layers
   - **Documentation:** https://worldview.earthdata.nasa.gov/

### 3. **MODIS Land Surface Temperature (LST)**
   - **Satellites Used:**
     - **Terra MODIS** - Morning passes (day/night)
     - **Aqua MODIS** - Afternoon passes (day/night)
   
   - **Data Layers:**
     - `MODIS_Terra_Land_Surface_Temp_Day`
     - `MODIS_Terra_Land_Surface_Temp_Night`
     - `MODIS_Aqua_Land_Surface_Temp_Day`
     - `MODIS_Aqua_Land_Surface_Temp_Night`
   
   - **Resolution:** 1km spatial resolution
   - **Temporal:** Near real-time (3-hour latency via LANCE)
   - **Coverage:** Global, including Manila region

### 4. **LANCE (Land, Atmosphere Near real-time Capability for EOS)**
   - **Purpose:** Near real-time data delivery
   - **Latency:** Typically 3 hours from satellite observation
   - **What it provides:** Rapid data access for emergency response and monitoring
   - **Documentation:** https://earthdata.nasa.gov/lance

---

## 🗺️ Mapping and Visualization APIs

### 5. **Leaflet.js**
   - **Purpose:** Interactive map visualization
   - **Type:** Open-source JavaScript library
   - **What it provides:** Map display, markers, heatmap layers
   - **Website:** https://leafletjs.com/

### 6. **OpenStreetMap (via Leaflet)**
   - **Purpose:** Base map tiles
   - **Type:** Open-source map data
   - **What it provides:** Street maps, building footprints
   - **Website:** https://www.openstreetmap.org/

---

## 🔧 Internal APIs (Flask Backend)

Your application exposes these RESTful API endpoints:

### 7. **Health Check**
   ```
   GET /api/health
   ```
   - Returns server status and timestamp

### 8. **Settlements**
   ```
   GET /api/settlements
   ```
   - Returns list of 6 informal settlements in Manila
   - Includes coordinates, vulnerability scores, population data

### 9. **Heat Data**
   ```
   GET /api/heat-data?lat={lat}&lon={lon}&date={date}
   ```
   - Returns MODIS LST data for specific coordinates
   - Parameters:
     - `lat`: Latitude (default: 14.5995)
     - `lon`: Longitude (default: 120.9842)
     - `date`: YYYY-MM-DD format

### 10. **Heatmap Data**
   ```
   GET /api/heatmap?date={date}
   ```
   - Returns regional heat grid for Manila
   - 20x20 grid covering Manila bounding box
   - Overlay data for settlements

### 11. **ML Predictions**
   ```
   GET /api/predictions?settlement_id={id}&days={days}
   ```
   - Returns ML-powered heat risk predictions
   - Parameters:
     - `settlement_id`: Settlement identifier
     - `days`: Forecast period (3, 7, or 14)
   - Uses Random Forest and Gradient Boosting models

### 12. **Analytics**
   ```
   GET /api/analytics?range={range}
   ```
   - Returns analytical insights and trends
   - Parameters:
     - `range`: Time range (7d, 30d, 90d)

---

## 🤖 Machine Learning

### 13. **Scikit-learn**
   - **Purpose:** ML model implementation
   - **Models Used:**
     - **Random Forest Regressor** - Temperature prediction
     - **Gradient Boosting Classifier** - Risk classification
   - **Website:** https://scikit-learn.org/

---

## 📊 Data Processing Libraries

### 14. **Pandas**
   - **Purpose:** Data manipulation and analysis
   - **What it does:** Process time series temperature data
   - **Website:** https://pandas.pydata.org/

### 15. **NumPy**
   - **Purpose:** Numerical computing
   - **What it does:** Array operations, statistical calculations
   - **Website:** https://numpy.org/

---

## 🎨 Frontend Libraries

### 16. **React**
   - **Purpose:** UI framework
   - **Version:** 18.2.0
   - **Website:** https://react.dev/

### 17. **React Bootstrap**
   - **Purpose:** UI components
   - **What it provides:** Responsive design components
   - **Website:** https://react-bootstrap.github.io/

### 18. **Chart.js / Recharts**
   - **Purpose:** Data visualization
   - **What it provides:** Charts and graphs for analytics
   - **Websites:** 
     - https://www.chartjs.org/
     - https://recharts.org/

### 19. **React Icons**
   - **Purpose:** Icon library
   - **What it provides:** Font Awesome icons
   - **Website:** https://react-icons.github.io/react-icons/

### 20. **Axios**
   - **Purpose:** HTTP client
   - **What it does:** API requests to Flask backend
   - **Website:** https://axios-http.com/

---

## 📍 Geographic Data

### Manila Bounding Box:
```javascript
{
  north: 14.7608,
  south: 14.4208,
  east: 121.1508,
  west: 120.7842
}
```

### Manila Center Coordinates:
```javascript
{
  lat: 14.5995,
  lon: 120.9842
}
```

### Target Settlements (6 major informal settlements):
1. **Tondo** - Largest urban poor community
2. **Baseco** - Port area settlement
3. **Parola Compound** - Near Manila Bay
4. **Isla Puting Bato** - Island community
5. **Happy Land** - Coastal settlement
6. **Vitas** - Urban dense area

---

## 🔑 API Authentication

### Current Implementation:
- **Development Mode:** No authentication required
- **CORS:** Enabled for localhost development

### For Production (Recommendations):
- NASA Earthdata Login required for real API access
- Register at: https://urs.earthdata.nasa.gov/
- API keys needed for GIBS/Worldview
- Implement OAuth2 for user authentication

---

## 📖 Key NASA Data Products

### MODIS Instrument:
- **Full Name:** Moderate Resolution Imaging Spectroradiometer
- **Satellites:** Terra (launched 1999), Aqua (launched 2002)
- **Orbit:** Polar sun-synchronous
- **Coverage:** Global, every 1-2 days
- **Bands:** 36 spectral bands
- **LST Accuracy:** ±1 Kelvin

### Data Processing:
1. **Raw Data:** MODIS L1B radiance data
2. **Processed:** LST product (MOD11/MYD11)
3. **Format:** HDF, GeoTIFF
4. **Quality:** QA/QC filtered for clouds and errors

---

## 🌐 Data Flow Architecture

```
NASA Satellites (Terra/Aqua MODIS)
          ↓
LANCE Near Real-Time Processing (3hr latency)
          ↓
NASA GIBS/Worldview APIs
          ↓
Flask Backend (nasa_data.py)
          ↓
ML Models (ml_predictions.py)
          ↓
REST API Endpoints
          ↓
React Frontend (Leaflet.js maps)
          ↓
User Interface
```

---

## 📚 Additional Resources

### NASA Documentation:
- **MODIS Overview:** https://modis.gsfc.nasa.gov/
- **GIBS Documentation:** https://nasa-gibs.github.io/gibs-api-docs/
- **Worldview:** https://worldview.earthdata.nasa.gov/
- **Earthdata Search:** https://search.earthdata.nasa.gov/
- **LANCE:** https://earthdata.nasa.gov/lance

### Scientific Papers:
- MODIS LST Algorithm: Wan & Dozier (1996)
- Urban Heat Island Studies using MODIS
- Heat index calculations (Steadman, Rothfusz)

### Development Resources:
- **Flask:** https://flask.palletsprojects.com/
- **React:** https://react.dev/
- **Leaflet:** https://leafletjs.com/
- **Scikit-learn:** https://scikit-learn.org/

---

## 🔬 Implementation Notes

### Current Data Source:
- **Development:** Sample data generator based on Manila climate patterns
- **Rationale:** For hackathon demo without API credentials
- **Realism:** Based on actual Manila temperature ranges (25-38°C)

### For Production Implementation:
```python
# Example real API call (requires authentication)
import requests

def fetch_real_modis_data(lat, lon, date):
    headers = {'Authorization': f'Bearer {NASA_TOKEN}'}
    url = f"https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/MODIS_Terra_Land_Surface_Temp_Day/default/{date}/GoogleMapsCompatible_Level7/{z}/{y}/{x}.png"
    response = requests.get(url, headers=headers)
    return process_temperature_data(response.content)
```

---

## 🎯 API Usage Summary

| API/Service | Purpose | Status | Required Auth |
|-------------|---------|--------|---------------|
| NASA GIBS | Satellite imagery | Configured | Yes (production) |
| NASA Worldview | Data layers | Configured | Yes (production) |
| MODIS LST | Temperature data | Simulated | Yes (production) |
| LANCE | Real-time data | Simulated | Yes (production) |
| Flask API | Backend services | Active | No |
| Leaflet.js | Map display | Active | No |
| OpenStreetMap | Base tiles | Active | No |
| Scikit-learn | ML models | Active | No |

---

**Note:** This application is designed for the NASA Space Hackathon 2025. For production deployment with real NASA data, you would need to register for NASA Earthdata credentials and implement proper authentication.

---

**Built for:** NASA Space Apps Challenge / NASA Space Hackathon 2025  
**Focus:** Urban heat vulnerability in Manila informal settlements  
**Data Source:** NASA MODIS satellite observations  
**Technology:** Python, Flask, React, Machine Learning
