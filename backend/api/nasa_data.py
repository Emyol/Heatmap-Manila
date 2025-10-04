import requests
import json
from datetime import datetime, timedelta
import numpy as np
from typing import Dict, List, Optional, Tuple
import time

class NASADataFetcher:
    """
    Fetches satellite data from NASA's LANCE and Worldview APIs
    Focuses on MODIS Land Surface Temperature (LST) data for Manila region
    """
    
    def __init__(self):
        self.base_url = "https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/"
        self.worldview_url = "https://worldview.earthdata.nasa.gov/api/v1/"
        
        # Manila coordinates and bounds
        self.manila_center = {"lat": 14.5995, "lon": 120.9842}
        self.manila_bounds = {
            "north": 14.7608,
            "south": 14.4208, 
            "east": 121.1508,
            "west": 120.7842
        }
        
        # MODIS LST layer configurations
        self.modis_layers = {
            "terra_day": "MODIS_Terra_Land_Surface_Temp_Day",
            "terra_night": "MODIS_Terra_Land_Surface_Temp_Night", 
            "aqua_day": "MODIS_Aqua_Land_Surface_Temp_Day",
            "aqua_night": "MODIS_Aqua_Land_Surface_Temp_Night"
        }
        
    def get_modis_lst_data(self, lat: float, lon: float, date: str) -> Dict:
        """
        Fetch MODIS Land Surface Temperature data for specific coordinates
        
        Args:
            lat: Latitude
            lon: Longitude  
            date: Date in YYYY-MM-DD format
            
        Returns:
            Dictionary containing temperature data
        """
        try:
            # Convert date format for NASA API
            date_obj = datetime.strptime(date, '%Y-%m-%d')
            date_str = date_obj.strftime('%Y-%m-%d')
            
            # Simulate NASA data fetch (in real implementation, use actual API)
            # For hackathon purposes, generate realistic sample data
            temp_data = self._generate_sample_temperature_data(lat, lon, date_obj)
            
            return {
                'coordinates': {'lat': lat, 'lon': lon},
                'date': date_str,
                'temperatures': temp_data,
                'source': 'MODIS_LST',
                'resolution': '1km'
            }
            
        except Exception as e:
            print(f"Error fetching MODIS data: {e}")
            return self._get_fallback_data(lat, lon, date)
    
    def get_regional_heat_data(self, bbox: Dict, date: str) -> Dict:
        """
        Get heat data for entire Manila region
        
        Args:
            bbox: Bounding box with north, south, east, west
            date: Date string
            
        Returns:
            Regional heat data grid
        """
        try:
            # Generate grid points within bounding box
            lat_points = np.linspace(bbox['south'], bbox['north'], 20)
            lon_points = np.linspace(bbox['west'], bbox['east'], 20)
            
            heat_grid = []
            date_obj = datetime.strptime(date, '%Y-%m-%d')
            
            for lat in lat_points:
                row = []
                for lon in lon_points:
                    temp_data = self._generate_sample_temperature_data(lat, lon, date_obj)
                    # Use daytime temperature as primary heat indicator
                    heat_value = temp_data.get('day_celsius', 25)
                    row.append({
                        'lat': float(lat),
                        'lon': float(lon), 
                        'temperature': heat_value,
                        'heat_index': self._calculate_simple_heat_index(heat_value)
                    })
                heat_grid.append(row)
            
            return {
                'grid_data': heat_grid,
                'bbox': bbox,
                'date': date,
                'resolution': '1km',
                'grid_size': {'rows': len(heat_grid), 'cols': len(heat_grid[0]) if heat_grid else 0}
            }
            
        except Exception as e:
            print(f"Error fetching regional data: {e}")
            return {'grid_data': [], 'error': str(e)}
    
    def get_historical_data(self, settlement_id: Optional[str], days: int = 30) -> List[Dict]:
        """
        Get historical temperature data for ML training
        
        Args:
            settlement_id: ID of settlement (optional)
            days: Number of days of historical data
            
        Returns:
            List of historical temperature records
        """
        try:
            end_date = datetime.now()
            historical_data = []
            
            # Use Manila center if no specific settlement
            coords = self.manila_center
            if settlement_id:
                coords = self._get_settlement_coordinates(settlement_id)
            
            for i in range(days):
                date = end_date - timedelta(days=i)
                temp_data = self._generate_sample_temperature_data(
                    coords['lat'], coords['lon'], date
                )
                
                historical_data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'timestamp': date.isoformat(),
                    'temperature_day': temp_data.get('day_celsius', 25),
                    'temperature_night': temp_data.get('night_celsius', 22),
                    'heat_index': temp_data.get('heat_index', 28),
                    'coordinates': coords,
                    'settlement_id': settlement_id
                })
            
            return sorted(historical_data, key=lambda x: x['date'])
            
        except Exception as e:
            print(f"Error fetching historical data: {e}")
            return []
    
    def _generate_sample_temperature_data(self, lat: float, lon: float, date: datetime) -> Dict:
        """
        Generate realistic sample temperature data for Manila
        Based on actual Manila climate patterns
        """
        # Base temperature varies by season (Philippines has wet/dry seasons)
        month = date.month
        
        # Manila typical temperatures (Celsius)
        if month in [12, 1, 2]:  # Cool dry season
            base_day = 30 + np.random.normal(0, 2)
            base_night = 23 + np.random.normal(0, 1.5)
        elif month in [3, 4, 5]:  # Hot dry season  
            base_day = 34 + np.random.normal(0, 3)
            base_night = 26 + np.random.normal(0, 2)
        else:  # Wet season
            base_day = 31 + np.random.normal(0, 2.5)
            base_night = 24 + np.random.normal(0, 1.5)
        
        # Urban heat island effect (closer to city center = hotter)
        city_center_lat, city_center_lon = 14.5995, 120.9842
        distance = ((lat - city_center_lat)**2 + (lon - city_center_lon)**2)**0.5
        heat_island_effect = max(0, 3 - distance * 10)  # Up to 3°C hotter in center
        
        day_temp = base_day + heat_island_effect
        night_temp = base_night + heat_island_effect * 0.6
        
        # Calculate simple heat index
        heat_index = self._calculate_simple_heat_index(day_temp)
        
        return {
            'day_celsius': round(day_temp, 1),
            'night_celsius': round(night_temp, 1),
            'day_fahrenheit': round(day_temp * 9/5 + 32, 1),
            'night_fahrenheit': round(night_temp * 9/5 + 32, 1),
            'heat_index': round(heat_index, 1),
            'urban_heat_effect': round(heat_island_effect, 1)
        }
    
    def _calculate_simple_heat_index(self, temp_celsius: float) -> float:
        """
        Calculate simplified heat index
        """
        # Assume 65% relative humidity (typical for Manila)
        humidity = 65
        temp_f = temp_celsius * 9/5 + 32
        
        # Simplified heat index formula
        if temp_f < 80:
            return temp_celsius
        
        hi = (0.5 * (temp_f + 61.0 + ((temp_f - 68.0) * 1.2) + (humidity * 0.094)))
        
        if hi > 80:
            # More complex formula for higher temperatures
            hi = (-42.379 + 2.04901523 * temp_f + 10.14333127 * humidity 
                  - 0.22475541 * temp_f * humidity - 6.83783e-3 * temp_f**2
                  - 5.481717e-2 * humidity**2 + 1.22874e-3 * temp_f**2 * humidity
                  + 8.5282e-4 * temp_f * humidity**2 - 1.99e-6 * temp_f**2 * humidity**2)
        
        # Convert back to Celsius
        return (hi - 32) * 5/9
    
    def _get_settlement_coordinates(self, settlement_id: str) -> Dict:
        """
        Get coordinates for specific settlement
        """
        # Sample settlement coordinates (would be from database in real app)
        settlements = {
            'tondo': {'lat': 14.6200, 'lon': 120.9400},
            'payatas': {'lat': 14.7000, 'lon': 121.1000}, 
            'happyland': {'lat': 14.6500, 'lon': 121.0000},
            'smokey_mountain': {'lat': 14.5800, 'lon': 120.9700}
        }
        
        return settlements.get(settlement_id, self.manila_center)
    
    def _get_fallback_data(self, lat: float, lon: float, date: str) -> Dict:
        """
        Fallback data when API calls fail
        """
        return {
            'coordinates': {'lat': lat, 'lon': lon},
            'date': date,
            'temperatures': {
                'day_celsius': 32.0,
                'night_celsius': 25.0,
                'heat_index': 35.0
            },
            'source': 'FALLBACK',
            'error': 'Using fallback data due to API unavailability'
        }