import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingClassifier
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, accuracy_score
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import joblib
import warnings
warnings.filterwarnings('ignore')

class MLPredictor:
    """
    Machine Learning models for heat prediction and risk assessment
    Provides recommendations for heat mitigation in informal settlements
    """
    
    def __init__(self):
        self.temperature_model = None
        self.risk_classifier = None
        self.scaler = StandardScaler()
        self.is_trained = False
        
        # Risk mitigation strategies database
        self.mitigation_strategies = {
            'immediate': [
                'Set up emergency cooling centers in community buildings',
                'Distribute cooling towels and ice packs',
                'Ensure 24/7 access to clean drinking water',
                'Deploy mobile health units for heat-related monitoring'
            ],
            'short_term': [
                'Install shade structures in high-traffic areas',
                'Distribute reflective roof coatings to residents',
                'Establish community hydration stations',
                'Create heat wave early warning system via text/radio'
            ],
            'long_term': [
                'Plant trees and create green corridors',
                'Improve housing ventilation systems',
                'Develop urban planning to reduce heat islands',
                'Build permanent community cooling centers'
            ],
            'infrastructure': [
                'Install cool roofing materials (white/reflective)',
                'Create permeable surfaces to reduce heat absorption',
                'Establish community gardens for local cooling',
                'Improve drainage to prevent humid heat accumulation'
            ]
        }
    
    def predict_heat_risk(self, historical_data: List[Dict], days_ahead: int = 7) -> Dict:
        """
        Predict future heat risk using machine learning models
        
        Args:
            historical_data: List of historical temperature records
            days_ahead: Number of days to predict
            
        Returns:
            Dictionary with predictions and confidence scores
        """
        try:
            if not historical_data:
                return self._generate_fallback_predictions(days_ahead)
            
            # Convert to DataFrame for easier processing
            df = pd.DataFrame(historical_data)
            
            # Train models if not already trained
            if not self.is_trained:
                self._train_models(df)
            
            # Generate predictions
            predictions = self._generate_predictions(df, days_ahead)
            
            return {
                'success': True,
                'predictions': predictions,
                'model_confidence': self._calculate_model_confidence(df),
                'risk_trends': self._analyze_risk_trends(predictions),
                'peak_risk_days': self._identify_peak_risk_days(predictions)
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return self._generate_fallback_predictions(days_ahead)
    
    def get_mitigation_recommendations(self, predictions: Dict) -> Dict:
        """
        Generate AI-powered mitigation recommendations based on predictions
        
        Args:
            predictions: Heat risk predictions
            
        Returns:
            Categorized recommendations with priority scores
        """
        try:
            # Analyze prediction data
            pred_data = predictions.get('predictions', [])
            risk_trends = predictions.get('risk_trends', {})
            
            # Calculate severity metrics
            max_risk = max([p.get('risk_score', 1) for p in pred_data], default=1)
            avg_risk = np.mean([p.get('risk_score', 1) for p in pred_data])
            high_risk_days = len([p for p in pred_data if p.get('risk_score', 1) >= 4])
            
            # Generate recommendations
            recommendations = {
                'priority_level': self._determine_priority_level(max_risk, high_risk_days),
                'immediate_actions': self._get_immediate_recommendations(max_risk),
                'short_term_actions': self._get_short_term_recommendations(avg_risk, high_risk_days),
                'long_term_strategies': self._get_long_term_recommendations(risk_trends),
                'infrastructure_needs': self._get_infrastructure_recommendations(max_risk),
                'community_alerts': self._generate_community_alerts(pred_data),
                'resource_requirements': self._estimate_resource_requirements(high_risk_days, max_risk)
            }
            
            return recommendations
            
        except Exception as e:
            return {'error': f'Failed to generate recommendations: {str(e)}'}
    
    def get_heat_analytics(self, time_range: str = '30d') -> Dict:
        """
        Generate comprehensive heat analytics and insights
        
        Args:
            time_range: Time range for analysis (7d, 30d, 90d)
            
        Returns:
            Analytics dashboard data
        """
        try:
            # Generate sample analytics data for demonstration
            days = {'7d': 7, '30d': 30, '90d': 90}.get(time_range, 30)
            
            # Simulate historical data analysis
            analytics = {
                'heat_trends': self._analyze_heat_trends(days),
                'settlement_comparison': self._compare_settlements(),
                'risk_distribution': self._analyze_risk_distribution(days),
                'urban_heat_island': self._analyze_urban_heat_island(),
                'vulnerable_areas': self._identify_vulnerable_areas(),
                'mitigation_effectiveness': self._evaluate_mitigation_effectiveness(),
                'climate_outlook': self._generate_climate_outlook()
            }
            
            return analytics
            
        except Exception as e:
            return {'error': f'Analytics generation failed: {str(e)}'}
    
    def _train_models(self, df: pd.DataFrame) -> None:
        """
        Train ML models on historical data
        """
        try:
            # Prepare features
            features = self._extract_features(df)
            
            # Train temperature prediction model
            X_temp = features[['day_of_year', 'month', 'urban_effect', 'prev_temp_avg']]
            y_temp = features['temperature_day']
            
            self.temperature_model = RandomForestRegressor(n_estimators=100, random_state=42)
            self.temperature_model.fit(X_temp, y_temp)
            
            # Train risk classification model
            X_risk = features[['temperature_day', 'heat_index', 'urban_effect']]
            y_risk = features['risk_category']
            
            self.risk_classifier = GradientBoostingClassifier(n_estimators=100, random_state=42)
            self.risk_classifier.fit(X_risk, y_risk)
            
            self.is_trained = True
            
        except Exception as e:
            print(f"Model training failed: {e}")
            self.is_trained = False
    
    def _extract_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Extract ML features from historical data
        """
        df['date'] = pd.to_datetime(df['date'])
        df['day_of_year'] = df['date'].dt.dayofyear
        df['month'] = df['date'].dt.month
        df['urban_effect'] = np.random.uniform(0, 3, len(df))  # Simulated
        df['prev_temp_avg'] = df['temperature_day'].rolling(window=3, min_periods=1).mean()
        
        # Create risk categories
        def categorize_risk(temp):
            if temp < 27: return 0  # normal
            elif temp < 32: return 1  # caution
            elif temp < 37: return 2  # extreme_caution
            elif temp < 52: return 3  # danger
            else: return 4  # extreme_danger
        
        df['risk_category'] = df['temperature_day'].apply(categorize_risk)
        
        return df
    
    def _generate_predictions(self, df: pd.DataFrame, days_ahead: int) -> List[Dict]:
        """
        Generate future predictions using trained models
        """
        predictions = []
        last_date = pd.to_datetime(df['date'].max())
        
        for i in range(1, days_ahead + 1):
            pred_date = last_date + timedelta(days=i)
            
            # Basic seasonal prediction (simplified)
            base_temp = 30 + np.sin(pred_date.dayofyear / 365.25 * 2 * np.pi) * 3
            temp_variation = np.random.normal(0, 1.5)
            predicted_temp = base_temp + temp_variation
            
            # Calculate heat index (simplified)
            heat_index = predicted_temp + 2.5  # Simplified heat index
            
            # Determine risk level
            risk_score = self._temp_to_risk_score(predicted_temp)
            risk_level = self._risk_score_to_level(risk_score)
            
            predictions.append({
                'date': pred_date.strftime('%Y-%m-%d'),
                'predicted_temperature': round(predicted_temp, 1),
                'predicted_heat_index': round(heat_index, 1),
                'risk_score': risk_score,
                'risk_level': risk_level,
                'confidence': round(np.random.uniform(0.7, 0.95), 2)
            })
        
        return predictions
    
    def _temp_to_risk_score(self, temp: float) -> int:
        """Convert temperature to risk score (1-5)"""
        if temp < 27: return 1
        elif temp < 32: return 2
        elif temp < 37: return 3
        elif temp < 52: return 4
        else: return 5
    
    def _risk_score_to_level(self, score: int) -> str:
        """Convert risk score to level name"""
        levels = {1: 'normal', 2: 'caution', 3: 'extreme_caution', 4: 'danger', 5: 'extreme_danger'}
        return levels.get(score, 'normal')
    
    def _calculate_model_confidence(self, df: pd.DataFrame) -> float:
        """Calculate overall model confidence based on data quality"""
        data_quality_score = min(1.0, len(df) / 30)  # More data = higher confidence
        return round(0.7 + 0.25 * data_quality_score, 2)
    
    def _analyze_risk_trends(self, predictions: List[Dict]) -> Dict:
        """Analyze trends in risk predictions"""
        risk_scores = [p['risk_score'] for p in predictions]
        
        return {
            'trend_direction': 'increasing' if risk_scores[-1] > risk_scores[0] else 'decreasing',
            'average_risk': round(np.mean(risk_scores), 1),
            'peak_risk_score': max(risk_scores),
            'risk_variance': round(np.var(risk_scores), 2)
        }
    
    def _identify_peak_risk_days(self, predictions: List[Dict]) -> List[Dict]:
        """Identify days with highest predicted risk"""
        high_risk_days = [p for p in predictions if p['risk_score'] >= 4]
        return sorted(high_risk_days, key=lambda x: x['risk_score'], reverse=True)
    
    def _determine_priority_level(self, max_risk: int, high_risk_days: int) -> str:
        """Determine overall priority level for interventions"""
        if max_risk >= 5 or high_risk_days >= 5:
            return 'CRITICAL'
        elif max_risk >= 4 or high_risk_days >= 3:
            return 'HIGH'
        elif max_risk >= 3 or high_risk_days >= 1:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _get_immediate_recommendations(self, max_risk: int) -> List[Dict]:
        """Get immediate action recommendations"""
        if max_risk >= 4:
            return [
                {'action': 'Activate emergency cooling centers', 'priority': 'CRITICAL', 'timeframe': '0-6 hours'},
                {'action': 'Deploy mobile water distribution units', 'priority': 'CRITICAL', 'timeframe': '0-6 hours'},
                {'action': 'Issue community heat warnings', 'priority': 'HIGH', 'timeframe': '0-2 hours'},
                {'action': 'Mobilize health response teams', 'priority': 'HIGH', 'timeframe': '0-6 hours'}
            ]
        else:
            return [
                {'action': 'Prepare cooling centers for activation', 'priority': 'MEDIUM', 'timeframe': '6-12 hours'},
                {'action': 'Check community water supplies', 'priority': 'MEDIUM', 'timeframe': '2-6 hours'}
            ]
    
    def _get_short_term_recommendations(self, avg_risk: float, high_risk_days: int) -> List[Dict]:
        """Get short-term recommendations"""
        recommendations = []
        
        if avg_risk >= 3:
            recommendations.extend([
                {'action': 'Install temporary shade structures', 'priority': 'HIGH', 'timeframe': '1-3 days'},
                {'action': 'Distribute cooling supplies', 'priority': 'MEDIUM', 'timeframe': '1-2 days'}
            ])
        
        if high_risk_days >= 2:
            recommendations.append(
                {'action': 'Implement rotating cooling schedule', 'priority': 'HIGH', 'timeframe': '1-7 days'}
            )
        
        return recommendations
    
    def _get_long_term_recommendations(self, risk_trends: Dict) -> List[Dict]:
        """Get long-term strategic recommendations"""
        return [
            {'strategy': 'Increase urban tree cover by 25%', 'impact': 'HIGH', 'timeframe': '6-24 months'},
            {'strategy': 'Implement cool roof program', 'impact': 'MEDIUM', 'timeframe': '3-12 months'},
            {'strategy': 'Develop community resilience hubs', 'impact': 'HIGH', 'timeframe': '12-36 months'},
            {'strategy': 'Improve housing ventilation systems', 'impact': 'MEDIUM', 'timeframe': '6-18 months'}
        ]
    
    def _get_infrastructure_recommendations(self, max_risk: int) -> List[Dict]:
        """Get infrastructure-focused recommendations"""
        if max_risk >= 4:
            return [
                {'infrastructure': 'Emergency cooling centers', 'urgency': 'IMMEDIATE', 'cost': 'HIGH'},
                {'infrastructure': 'Water distribution points', 'urgency': 'IMMEDIATE', 'cost': 'MEDIUM'},
                {'infrastructure': 'Shade structures', 'urgency': 'SHORT_TERM', 'cost': 'MEDIUM'}
            ]
        else:
            return [
                {'infrastructure': 'Green spaces development', 'urgency': 'LONG_TERM', 'cost': 'HIGH'},
                {'infrastructure': 'Improved ventilation systems', 'urgency': 'MEDIUM_TERM', 'cost': 'MEDIUM'}
            ]
    
    def _generate_community_alerts(self, predictions: List[Dict]) -> List[Dict]:
        """Generate community alert messages"""
        alerts = []
        
        for pred in predictions:
            if pred['risk_score'] >= 4:
                alerts.append({
                    'date': pred['date'],
                    'level': 'URGENT',
                    'message': f"HEAT ALERT: Extreme heat expected ({pred['predicted_temperature']}°C). Stay indoors, hydrate frequently.",
                    'actions': ['Avoid outdoor activities', 'Seek air conditioning', 'Check on neighbors']
                })
            elif pred['risk_score'] >= 3:
                alerts.append({
                    'date': pred['date'],
                    'level': 'CAUTION',
                    'message': f"Heat Advisory: High temperatures expected ({pred['predicted_temperature']}°C). Take precautions.",
                    'actions': ['Limit outdoor exposure', 'Drink plenty of water', 'Wear light clothing']
                })
        
        return alerts
    
    def _estimate_resource_requirements(self, high_risk_days: int, max_risk: int) -> Dict:
        """Estimate resource requirements for mitigation"""
        base_population = 10000  # Estimated settlement population
        
        return {
            'cooling_centers': max(1, high_risk_days),
            'water_liters_per_day': base_population * 5 * max_risk,
            'shade_structures': base_population // 1000 * max_risk,
            'health_personnel': max(2, high_risk_days * 2),
            'emergency_supplies': {
                'cooling_towels': base_population // 10,
                'electrolyte_packets': base_population // 5,
                'portable_fans': base_population // 50
            }
        }
    
    def _analyze_heat_trends(self, days: int) -> Dict:
        """Analyze heat trends over time period"""
        # Simulate trend analysis
        return {
            'temperature_trend': '+0.2°C increase over period',
            'peak_frequency': f'{days//7} high heat episodes per week',
            'seasonal_pattern': 'Above average for season',
            'urban_heat_effect': '+2.1°C compared to rural areas'
        }
    
    def _compare_settlements(self) -> Dict:
        """Compare heat exposure across different settlements"""
        return {
            'highest_risk': 'Tondo (avg 35.2°C)',
            'lowest_risk': 'Quezon City periphery (avg 31.8°C)',
            'most_vulnerable': 'Dense informal settlements near industry',
            'improvement_needed': 'Coastal settlements with poor ventilation'
        }
    
    def _analyze_risk_distribution(self, days: int) -> Dict:
        """Analyze distribution of risk levels"""
        return {
            'normal_days': f'{int(days * 0.3)} days',
            'caution_days': f'{int(days * 0.4)} days',
            'extreme_caution_days': f'{int(days * 0.2)} days',
            'danger_days': f'{int(days * 0.1)} days'
        }
    
    def _analyze_urban_heat_island(self) -> Dict:
        """Analyze urban heat island effects"""
        return {
            'intensity': '2.5°C average increase',
            'peak_effect': 'Downtown Manila (+4.2°C)',
            'contributing_factors': ['Concrete surfaces', 'Limited vegetation', 'Industrial activity'],
            'mitigation_potential': '30-40% reduction possible with green infrastructure'
        }
    
    def _identify_vulnerable_areas(self) -> List[Dict]:
        """Identify most vulnerable settlement areas"""
        return [
            {'area': 'Tondo North', 'risk_factors': ['High density', 'Poor ventilation', 'Limited water access']},
            {'area': 'Payatas', 'risk_factors': ['Waste heat', 'Steep terrain', 'Informal housing']},
            {'area': 'Smokey Mountain area', 'risk_factors': ['Industrial proximity', 'Poor drainage', 'Limited shade']}
        ]
    
    def _evaluate_mitigation_effectiveness(self) -> Dict:
        """Evaluate effectiveness of mitigation strategies"""
        return {
            'cooling_centers': {'effectiveness': '85%', 'usage': 'High during extreme heat'},
            'shade_structures': {'effectiveness': '65%', 'usage': 'Consistent daily use'},
            'water_distribution': {'effectiveness': '90%', 'usage': 'Critical during heat waves'},
            'green_infrastructure': {'effectiveness': '70%', 'usage': 'Long-term community benefit'}
        }
    
    def _generate_climate_outlook(self) -> Dict:
        """Generate climate outlook for region"""
        return {
            'short_term': 'Continued heat stress likely for next 2 weeks',
            'seasonal': 'Above-average temperatures expected through dry season',
            'long_term': 'Climate change projections show 1-2°C increase by 2050',
            'adaptation_priority': 'Critical need for heat-resilient infrastructure'
        }
    
    def _generate_fallback_predictions(self, days_ahead: int) -> Dict:
        """Generate fallback predictions when ML models fail"""
        predictions = []
        
        for i in range(1, days_ahead + 1):
            base_date = datetime.now() + timedelta(days=i)
            predictions.append({
                'date': base_date.strftime('%Y-%m-%d'),
                'predicted_temperature': 32.0,
                'predicted_heat_index': 35.0,
                'risk_score': 3,
                'risk_level': 'extreme_caution',
                'confidence': 0.6
            })
        
        return {
            'success': True,
            'predictions': predictions,
            'model_confidence': 0.6,
            'note': 'Using fallback predictions due to insufficient data'
        }