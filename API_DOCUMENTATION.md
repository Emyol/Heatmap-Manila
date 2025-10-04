# API Documentation - Manila Heat Index Analyzer

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### 1. Health Check

**GET** `/health`

Check API status.

**Response:**

```json
{
  "status": "healthy",
  "timestamp": "2024-10-04T10:30:00Z"
}
```

### 2. Get Settlements

**GET** `/settlements`

Get list of all informal settlements with basic information.

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "tondo",
      "name": "Tondo",
      "description": "Largest urban poor district in Manila",
      "coordinates": { "lat": 14.62, "lon": 120.94 },
      "population": 650000,
      "vulnerability_score": 8.5,
      "primary_risk_factors": [
        "High building density",
        "Limited green space",
        "Poor ventilation"
      ]
    }
  ],
  "count": 6
}
```

### 3. Get Heat Data

**GET** `/heat-data`

Get current heat index data for specific location.

**Parameters:**

- `lat` (float, optional): Latitude (default: 14.5995)
- `lon` (float, optional): Longitude (default: 120.9842)
- `date` (string, optional): Date in YYYY-MM-DD format (default: today)

**Response:**

```json
{
  "success": true,
  "data": {
    "day_heat_index": 35.2,
    "night_heat_index": 28.5,
    "day_risk_level": "extreme_caution",
    "night_risk_level": "caution",
    "comfort_score": 65.3,
    "recommendations": ["Avoid prolonged outdoor exposure", "Stay hydrated"]
  },
  "location": { "lat": 14.5995, "lon": 120.9842 },
  "date": "2024-10-04"
}
```

### 4. Get Heatmap Data

**GET** `/heatmap`

Get regional heatmap data for Manila area.

**Parameters:**

- `date` (string, optional): Date in YYYY-MM-DD format (default: today)

**Response:**

```json
{
  "success": true,
  "heatmap_data": {
    "grid_data": [
      [
        {
          "lat": 14.4208,
          "lon": 120.7842,
          "temperature": 32.1,
          "heat_index": 35.2
        }
      ]
    ],
    "bbox": {
      "north": 14.7608,
      "south": 14.4208,
      "east": 121.1508,
      "west": 120.7842
    }
  },
  "settlement_data": [
    {
      "settlement_id": "tondo",
      "settlement_name": "Tondo",
      "heat_analysis": {
        "adjusted_temperature": 34.5,
        "population_at_risk": 390000,
        "adjusted_risk_score": 9.1
      }
    }
  ]
}
```

### 5. Get ML Predictions

**GET** `/predictions`

Get machine learning predictions for heat risk.

**Parameters:**

- `settlement_id` (string, optional): Settlement ID to focus on
- `days` (int, optional): Number of days to predict (default: 7)

**Response:**

```json
{
  "success": true,
  "predictions": [
    {
      "date": "2024-10-05",
      "predicted_temperature": 33.2,
      "predicted_heat_index": 36.1,
      "risk_score": 3,
      "risk_level": "extreme_caution",
      "confidence": 0.85
    }
  ],
  "recommendations": {
    "priority_level": "HIGH",
    "immediate_actions": [
      {
        "action": "Activate emergency cooling centers",
        "priority": "CRITICAL",
        "timeframe": "0-6 hours"
      }
    ],
    "community_alerts": [
      {
        "date": "2024-10-05",
        "level": "URGENT",
        "message": "HEAT ALERT: Extreme heat expected (35.2°C)"
      }
    ]
  }
}
```

### 6. Get Analytics

**GET** `/analytics`

Get comprehensive heat analytics and insights.

**Parameters:**

- `range` (string, optional): Time range for analysis (7d, 30d, 90d, default: 30d)

**Response:**

```json
{
  "success": true,
  "analytics": {
    "heat_trends": {
      "temperature_trend": "+0.2°C increase over period",
      "peak_frequency": "4 high heat episodes per week"
    },
    "settlement_comparison": {
      "highest_risk": "Tondo (avg 35.2°C)",
      "lowest_risk": "Quezon City periphery (avg 31.8°C)"
    },
    "urban_heat_island": {
      "intensity": "2.5°C average increase",
      "peak_effect": "Downtown Manila (+4.2°C)"
    }
  }
}
```

## Error Responses

All endpoints return errors in this format:

```json
{
  "success": false,
  "error": "Error description"
}
```

Common HTTP status codes:

- `200`: Success
- `400`: Bad Request (invalid parameters)
- `500`: Internal Server Error

## Rate Limiting

No rate limiting is currently implemented for the hackathon version.

## Authentication

No authentication is required for the hackathon version.

## Data Sources

- **NASA MODIS Land Surface Temperature**: Primary satellite data source
- **LANCE Near Real-Time Data**: 3-hour latency satellite observations
- **Settlement Database**: Manually curated informal settlement data

## Notes

- All temperatures are in Celsius
- Heat index calculations assume 65% relative humidity (Manila average)
- Vulnerability scores range from 0-10 (higher = more vulnerable)
- ML predictions use simplified models suitable for demonstration purposes
