import numpy as np
from typing import Dict, List
import math

class HeatIndexCalculator:
    """
    Calculate heat index and thermal comfort metrics
    Specialized for tropical climate conditions like Manila
    """
    
    def __init__(self):
        # Heat index thresholds (Celsius)
        self.heat_categories = {
            'normal': (0, 27),
            'caution': (27, 32),
            'extreme_caution': (32, 37),
            'danger': (37, 52),
            'extreme_danger': (52, 100)
        }
        
        # Manila-specific humidity assumptions
        self.default_humidity = 65  # Average relative humidity in Manila
        
    def calculate_heat_index(self, satellite_data: Dict) -> Dict:
        """
        Calculate heat index from satellite temperature data
        
        Args:
            satellite_data: Temperature data from NASA satellites
            
        Returns:
            Dictionary with heat index calculations and risk assessments
        """
        try:
            temps = satellite_data.get('temperatures', {})
            
            # Get temperatures
            day_temp = temps.get('day_celsius', 25)
            night_temp = temps.get('night_celsius', 22)
            
            # Calculate heat indices
            day_heat_index = self._calculate_heat_index_celsius(day_temp, self.default_humidity)
            night_heat_index = self._calculate_heat_index_celsius(night_temp, self.default_humidity)
            
            # Calculate risk levels
            day_risk = self._get_risk_category(day_heat_index)
            night_risk = self._get_risk_category(night_heat_index)
            
            # Calculate thermal comfort
            comfort_score = self._calculate_comfort_score(day_heat_index, night_heat_index)
            
            # Urban heat island adjustment
            urban_effect = temps.get('urban_heat_effect', 0)
            adjusted_heat_index = day_heat_index + urban_effect * 0.8
            
            return {
                'day_heat_index': round(day_heat_index, 1),
                'night_heat_index': round(night_heat_index, 1),
                'adjusted_heat_index': round(adjusted_heat_index, 1),
                'day_risk_level': day_risk,
                'night_risk_level': night_risk,
                'comfort_score': round(comfort_score, 1),
                'humidity_assumed': self.default_humidity,
                'risk_assessment': self._generate_risk_assessment(day_risk, night_risk),
                'recommendations': self._get_heat_recommendations(day_risk, urban_effect)
            }
            
        except Exception as e:
            return {'error': f'Heat index calculation failed: {str(e)}'}
    
    def calculate_regional_heat_index(self, grid_data: List[List[Dict]]) -> List[List[Dict]]:
        """
        Calculate heat index for entire regional grid
        
        Args:
            grid_data: 2D grid of temperature data points
            
        Returns:
            Grid with added heat index calculations
        """
        result_grid = []
        
        for row in grid_data:
            result_row = []
            for point in row:
                temp = point.get('temperature', 25)
                heat_index = self._calculate_heat_index_celsius(temp, self.default_humidity)
                risk_level = self._get_risk_category(heat_index)
                
                enhanced_point = point.copy()
                enhanced_point.update({
                    'heat_index': round(heat_index, 1),
                    'risk_level': risk_level,
                    'risk_score': self._get_risk_score(risk_level)
                })
                result_row.append(enhanced_point)
            result_grid.append(result_row)
        
        return result_grid
    
    def _calculate_heat_index_celsius(self, temp_celsius: float, humidity: float) -> float:
        """
        Calculate heat index using temperature in Celsius and relative humidity
        
        Args:
            temp_celsius: Temperature in Celsius
            humidity: Relative humidity percentage (0-100)
            
        Returns:
            Heat index in Celsius
        """
        # Convert to Fahrenheit for calculation
        temp_f = temp_celsius * 9/5 + 32
        
        # If temperature is below 80°F (26.7°C), heat index equals temperature
        if temp_f < 80:
            return temp_celsius
        
        # Rothfusz equation for heat index
        c1 = -42.379
        c2 = 2.04901523
        c3 = 10.14333127
        c4 = -0.22475541
        c5 = -0.00683783
        c6 = -0.05481717
        c7 = 0.00122874
        c8 = 0.00085282
        c9 = -0.00000199
        
        T = temp_f
        R = humidity
        
        # Calculate heat index in Fahrenheit
        hi_f = (c1 + c2*T + c3*R + c4*T*R + c5*T*T + c6*R*R + 
                c7*T*T*R + c8*T*R*R + c9*T*T*R*R)
        
        # Adjustments for extreme conditions
        if R < 13 and 80 <= T <= 112:
            adjustment = ((13 - R) / 4) * math.sqrt((17 - abs(T - 95)) / 17)
            hi_f -= adjustment
        elif R > 85 and 80 <= T <= 87:
            adjustment = ((R - 85) / 10) * ((87 - T) / 5)
            hi_f += adjustment
        
        # Convert back to Celsius
        return (hi_f - 32) * 5/9
    
    def _get_risk_category(self, heat_index: float) -> str:
        """
        Determine risk category based on heat index
        """
        for category, (min_temp, max_temp) in self.heat_categories.items():
            if min_temp <= heat_index < max_temp:
                return category
        return 'extreme_danger'
    
    def _get_risk_score(self, risk_level: str) -> int:
        """
        Convert risk level to numerical score for visualization
        """
        risk_scores = {
            'normal': 1,
            'caution': 2,
            'extreme_caution': 3,
            'danger': 4,
            'extreme_danger': 5
        }
        return risk_scores.get(risk_level, 3)
    
    def _calculate_comfort_score(self, day_hi: float, night_hi: float) -> float:
        """
        Calculate thermal comfort score (0-100, higher is more comfortable)
        """
        # Ideal range for tropical climate: 24-28°C
        ideal_temp = 26
        
        day_deviation = abs(day_hi - ideal_temp)
        night_deviation = abs(night_hi - ideal_temp)
        
        # Calculate comfort (inversely related to deviation)
        day_comfort = max(0, 100 - day_deviation * 10)
        night_comfort = max(0, 100 - night_deviation * 10)
        
        # Weight day temperature more heavily (when people are most active)
        return (day_comfort * 0.7 + night_comfort * 0.3)
    
    def _generate_risk_assessment(self, day_risk: str, night_risk: str) -> Dict:
        """
        Generate comprehensive risk assessment
        """
        risk_descriptions = {
            'normal': 'Normal conditions. No special precautions needed.',
            'caution': 'Fatigue possible with prolonged exposure and/or physical activity.',
            'extreme_caution': 'Heat exhaustion and heat cramps possible with prolonged exposure.',
            'danger': 'Heat exhaustion and heat stroke likely with prolonged exposure.',
            'extreme_danger': 'Heat stroke imminent. Avoid outdoor activities.'
        }
        
        # Determine overall risk (use highest of day/night)
        overall_risk = day_risk if self._get_risk_score(day_risk) >= self._get_risk_score(night_risk) else night_risk
        
        return {
            'overall_risk': overall_risk,
            'day_risk': day_risk,
            'night_risk': night_risk,
            'description': risk_descriptions.get(overall_risk, 'Unknown risk level'),
            'vulnerable_populations': self._get_vulnerable_populations_warning(overall_risk)
        }
    
    def _get_vulnerable_populations_warning(self, risk_level: str) -> str:
        """
        Generate warnings for vulnerable populations
        """
        if risk_level in ['danger', 'extreme_danger']:
            return ('High risk for elderly, children, pregnant women, and those with chronic illnesses. '
                   'Immediate cooling measures recommended for informal settlements.')
        elif risk_level == 'extreme_caution':
            return ('Increased risk for vulnerable populations. Ensure access to shade and hydration.')
        elif risk_level == 'caution':
            return ('Monitor vulnerable individuals. Provide adequate ventilation and hydration.')
        else:
            return 'Normal precautions sufficient for most populations.'
    
    def _get_heat_recommendations(self, risk_level: str, urban_effect: float) -> List[str]:
        """
        Generate specific recommendations based on heat risk and urban heat island effect
        """
        recommendations = []
        
        # Base recommendations by risk level
        if risk_level == 'normal':
            recommendations.extend([
                'Maintain normal activities with adequate hydration',
                'Ensure proper ventilation in living spaces'
            ])
        elif risk_level == 'caution':
            recommendations.extend([
                'Increase fluid intake throughout the day',
                'Limit strenuous outdoor activities during peak hours (10 AM - 4 PM)',
                'Seek shade when outdoors'
            ])
        elif risk_level == 'extreme_caution':
            recommendations.extend([
                'Avoid prolonged outdoor exposure during hottest hours',
                'Drink water regularly, even if not thirsty',
                'Wear light-colored, loose-fitting clothing',
                'Take frequent rest breaks in shaded or cooled areas'
            ])
        elif risk_level == 'danger':
            recommendations.extend([
                'Minimize outdoor activities between 10 AM - 6 PM',
                'Stay in air-conditioned or well-ventilated spaces',
                'Monitor for signs of heat exhaustion',
                'Check on elderly and vulnerable community members'
            ])
        elif risk_level == 'extreme_danger':
            recommendations.extend([
                'Avoid all non-essential outdoor activities',
                'Seek immediate cooling if available',
                'Watch for heat stroke symptoms',
                'Community cooling centers should be activated'
            ])
        
        # Additional recommendations for high urban heat island effect
        if urban_effect > 2:
            recommendations.extend([
                'Prioritize green space development to reduce urban heat',
                'Consider reflective roofing materials',
                'Implement community cooling strategies',
                'Increase tree cover in settlement areas'
            ])
        
        return recommendations