from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import os
from dotenv import load_dotenv

# Import our custom modules
from api.nasa_data import NASADataFetcher
from api.heat_index import HeatIndexCalculator
from api.ml_predictions import MLPredictor
from models.settlements import ManilaSettlements

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize our services
nasa_fetcher = NASADataFetcher()
heat_calculator = HeatIndexCalculator()
ml_predictor = MLPredictor()
settlements = ManilaSettlements()

@app.route('/')
def index():
    return jsonify({
        'message': 'Manila Heat Index Analyzer API',
        'version': '1.0.0',
        'description': 'NASA Space Hackathon 2025 - Heat index analysis for Manila informal settlements'
    })

@app.route('/api/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/settlements')
def get_settlements():
    """Get list of informal settlements in Manila with coordinates"""
    try:
        settlement_data = settlements.get_all_settlements()
        return jsonify({
            'success': True,
            'data': settlement_data,
            'count': len(settlement_data)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/heat-data')
def get_heat_data():
    """Get current heat index data for Manila area"""
    try:
        # Get query parameters
        lat = request.args.get('lat', 14.5995, type=float)  # Manila latitude
        lon = request.args.get('lon', 120.9842, type=float)  # Manila longitude
        date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
        
        # Fetch NASA satellite data
        satellite_data = nasa_fetcher.get_modis_lst_data(lat, lon, date)
        
        # Calculate heat index
        heat_data = heat_calculator.calculate_heat_index(satellite_data)
        
        return jsonify({
            'success': True,
            'data': heat_data,
            'location': {'lat': lat, 'lon': lon},
            'date': date
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/heatmap')
def get_heatmap_data():
    """Get heatmap data for Manila region"""
    try:
        # Manila bounding box
        bbox = {
            'north': 14.7608,
            'south': 14.4208,
            'east': 121.1508,
            'west': 120.7842
        }
        
        date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
        
        # Get satellite data for the region
        heatmap_data = nasa_fetcher.get_regional_heat_data(bbox, date)
        
        # Process for settlements
        settlement_heat_data = settlements.overlay_heat_data(heatmap_data)
        
        return jsonify({
            'success': True,
            'heatmap_data': heatmap_data,
            'settlement_data': settlement_heat_data,
            'bbox': bbox,
            'date': date
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/predictions')
def get_ml_predictions():
    """Get ML predictions for heat risk and recommendations"""
    try:
        settlement_id = request.args.get('settlement_id')
        days_ahead = request.args.get('days', 7, type=int)
        
        # Get historical data for ML model
        historical_data = nasa_fetcher.get_historical_data(settlement_id, days=30)
        
        # Generate predictions
        prediction_result = ml_predictor.predict_heat_risk(historical_data, days_ahead)
        
        # Get recommendations
        recommendations = ml_predictor.get_mitigation_recommendations(prediction_result)
        
        return jsonify({
            'success': True,
            'predictions': prediction_result.get('predictions', []),
            'recommendations': recommendations,
            'settlement_id': settlement_id,
            'forecast_days': days_ahead,
            'model_confidence': prediction_result.get('model_confidence'),
            'risk_trends': prediction_result.get('risk_trends')
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics')
def get_analytics():
    """Get analytics and insights for heat patterns"""
    try:
        time_range = request.args.get('range', '30d')  # 7d, 30d, 90d
        
        # Get analytics data
        analytics = ml_predictor.get_heat_analytics(time_range)
        
        return jsonify({
            'success': True,
            'analytics': analytics,
            'time_range': time_range
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)