from typing import Dict, List, Optional
import json
import numpy as np

class ManilaSettlements:
    """
    Data model for Manila informal settlements with geographic and demographic data
    """
    
    def __init__(self):
        # Major informal settlements in Manila with coordinates and characteristics
        self.settlements_data = {
            'tondo': {
                'id': 'tondo',
                'name': 'Tondo',
                'description': 'Largest urban poor district in Manila',
                'coordinates': {'lat': 14.6200, 'lon': 120.9400},
                'population': 650000,
                'area_km2': 8.65,
                'density_per_km2': 75144,
                'characteristics': {
                    'housing_type': 'Mixed informal/formal',
                    'water_access': 'Limited',
                    'electricity': 'Partial grid coverage',
                    'drainage': 'Poor',
                    'vulnerability_score': 8.5
                },
                'heat_risk_factors': [
                    'High building density',
                    'Limited green space',
                    'Poor ventilation',
                    'Proximity to industrial areas',
                    'Concrete surfaces'
                ]
            },
            'payatas': {
                'id': 'payatas',
                'name': 'Payatas',
                'description': 'Former dumpsite area with steep terrain',
                'coordinates': {'lat': 14.7000, 'lon': 121.1000},
                'population': 75000,
                'area_km2': 2.1,
                'density_per_km2': 35714,
                'characteristics': {
                    'housing_type': 'Informal settlements',
                    'water_access': 'Very limited',
                    'electricity': 'Informal connections',
                    'drainage': 'Very poor',
                    'vulnerability_score': 9.2
                },
                'heat_risk_factors': [
                    'Waste decomposition heat',
                    'Steep terrain limits air circulation',
                    'Makeshift housing materials',
                    'Limited shade',
                    'Poor waste management'
                ]
            },
            'happyland': {
                'id': 'happyland',
                'name': 'Happyland',
                'description': 'Reclaimed land settlement in Taguig',
                'coordinates': {'lat': 14.6500, 'lon': 121.0000},
                'population': 45000,
                'area_km2': 1.8,
                'density_per_km2': 25000,
                'characteristics': {
                    'housing_type': 'Informal settlements',
                    'water_access': 'Limited',
                    'electricity': 'Partial coverage',
                    'drainage': 'Flood-prone',
                    'vulnerability_score': 8.8
                },
                'heat_risk_factors': [
                    'Low elevation flooding',
                    'High humidity retention',
                    'Limited infrastructure',
                    'Dense housing layout',
                    'Lack of urban planning'
                ]
            },
            'smokey_mountain': {
                'id': 'smokey_mountain',
                'name': 'Smokey Mountain Area',
                'description': 'Former dumpsite, now mixed development',
                'coordinates': {'lat': 14.5800, 'lon': 120.9700},
                'population': 25000,
                'area_km2': 1.2,
                'density_per_km2': 20833,
                'characteristics': {
                    'housing_type': 'Mixed redevelopment',
                    'water_access': 'Improved',
                    'electricity': 'Grid connected',
                    'drainage': 'Improved',
                    'vulnerability_score': 6.5
                },
                'heat_risk_factors': [
                    'Residual ground heat',
                    'Industrial proximity',
                    'Limited green space',
                    'Concrete infrastructure',
                    'Urban heat absorption'
                ]
            },
            'baseco': {
                'id': 'baseco',
                'name': 'Baseco',
                'description': 'Coastal informal settlement',
                'coordinates': {'lat': 14.5600, 'lon': 120.9900},
                'population': 65000,
                'area_km2': 1.5,
                'density_per_km2': 43333,
                'characteristics': {
                    'housing_type': 'Informal coastal housing',
                    'water_access': 'Limited clean water',
                    'electricity': 'Informal connections',
                    'drainage': 'Poor, flood-prone',
                    'vulnerability_score': 8.9
                },
                'heat_risk_factors': [
                    'High humidity from coast',
                    'Poor ventilation',
                    'Metal roofing heat absorption',
                    'Limited escape routes',
                    'Saltwater corrosion affects cooling systems'
                ]
            },
            'navotas_fish_port': {
                'id': 'navotas_fish_port',
                'name': 'Navotas Fish Port Area',
                'description': 'Settlement around major fish market',
                'coordinates': {'lat': 14.6700, 'lon': 120.9200},
                'population': 35000,
                'area_km2': 1.0,
                'density_per_km2': 35000,
                'characteristics': {
                    'housing_type': 'Mixed informal/commercial',
                    'water_access': 'Commercial access',
                    'electricity': 'Commercial grid',
                    'drainage': 'Commercial systems',
                    'vulnerability_score': 7.2
                },
                'heat_risk_factors': [
                    'Fish processing heat generation',
                    'High humidity from fishing activities',
                    'Limited residential green space',
                    'Commercial vehicle emissions',
                    'Crowded market conditions'
                ]
            }
        }
    
    def get_all_settlements(self) -> List[Dict]:
        """
        Get list of all settlements with basic information
        """
        settlements_list = []
        
        for settlement_id, data in self.settlements_data.items():
            settlement_summary = {
                'id': settlement_id,
                'name': data['name'],
                'description': data['description'],
                'coordinates': data['coordinates'],
                'population': data['population'],
                'vulnerability_score': data['characteristics']['vulnerability_score'],
                'primary_risk_factors': data['heat_risk_factors'][:3]  # Top 3 risk factors
            }
            settlements_list.append(settlement_summary)
        
        # Sort by vulnerability score (highest first)
        settlements_list.sort(key=lambda x: x['vulnerability_score'], reverse=True)
        
        return settlements_list
    
    def get_settlement_details(self, settlement_id: str) -> Optional[Dict]:
        """
        Get detailed information for specific settlement
        """
        return self.settlements_data.get(settlement_id)
    
    def overlay_heat_data(self, heatmap_data: Dict) -> List[Dict]:
        """
        Overlay heat data with settlement information
        
        Args:
            heatmap_data: Regional heat data grid
            
        Returns:
            Settlement-specific heat analysis
        """
        settlement_heat_analysis = []
        
        grid_data = heatmap_data.get('grid_data', [])
        if not grid_data:
            return settlement_heat_analysis
        
        for settlement_id, settlement_info in self.settlements_data.items():
            coords = settlement_info['coordinates']
            
            # Find closest grid point to settlement
            closest_heat_data = self._find_closest_grid_point(coords, grid_data)
            
            if closest_heat_data:
                # Calculate settlement-specific heat metrics
                heat_analysis = self._calculate_settlement_heat_metrics(
                    settlement_info, closest_heat_data
                )
                
                settlement_heat_analysis.append({
                    'settlement_id': settlement_id,
                    'settlement_name': settlement_info['name'],
                    'coordinates': coords,
                    'population': settlement_info['population'],
                    'heat_data': closest_heat_data,
                    'heat_analysis': heat_analysis,
                    'vulnerability_assessment': self._assess_heat_vulnerability(settlement_info, closest_heat_data)
                })
        
        # Sort by heat risk (highest first)
        settlement_heat_analysis.sort(
            key=lambda x: x['heat_analysis']['adjusted_risk_score'], 
            reverse=True
        )
        
        return settlement_heat_analysis
    
    def get_settlements_in_bbox(self, bbox: Dict) -> List[Dict]:
        """
        Get settlements within specified bounding box
        """
        settlements_in_area = []
        
        for settlement_id, data in self.settlements_data.items():
            coords = data['coordinates']
            
            if (bbox['south'] <= coords['lat'] <= bbox['north'] and 
                bbox['west'] <= coords['lon'] <= bbox['east']):
                
                settlements_in_area.append({
                    'id': settlement_id,
                    'name': data['name'],
                    'coordinates': coords,
                    'population': data['population'],
                    'vulnerability_score': data['characteristics']['vulnerability_score']
                })
        
        return settlements_in_area
    
    def get_high_risk_settlements(self, risk_threshold: float = 8.0) -> List[Dict]:
        """
        Get settlements with vulnerability score above threshold
        """
        high_risk_settlements = []
        
        for settlement_id, data in self.settlements_data.items():
            vulnerability_score = data['characteristics']['vulnerability_score']
            
            if vulnerability_score >= risk_threshold:
                high_risk_settlements.append({
                    'id': settlement_id,
                    'name': data['name'],
                    'coordinates': data['coordinates'],
                    'population': data['population'],
                    'vulnerability_score': vulnerability_score,
                    'risk_factors': data['heat_risk_factors'],
                    'infrastructure_status': data['characteristics']
                })
        
        return sorted(high_risk_settlements, key=lambda x: x['vulnerability_score'], reverse=True)
    
    def _find_closest_grid_point(self, target_coords: Dict, grid_data: List[List[Dict]]) -> Optional[Dict]:
        """
        Find the closest grid point to target coordinates
        """
        min_distance = float('inf')
        closest_point = None
        
        for row in grid_data:
            for point in row:
                if 'lat' in point and 'lon' in point:
                    # Calculate simple Euclidean distance
                    distance = ((point['lat'] - target_coords['lat'])**2 + 
                              (point['lon'] - target_coords['lon'])**2)**0.5
                    
                    if distance < min_distance:
                        min_distance = distance
                        closest_point = point.copy()
                        closest_point['distance_km'] = distance * 111  # Approximate km conversion
        
        return closest_point
    
    def _calculate_settlement_heat_metrics(self, settlement_info: Dict, heat_data: Dict) -> Dict:
        """
        Calculate settlement-specific heat metrics
        """
        base_temperature = heat_data.get('temperature', 30)
        base_heat_index = heat_data.get('heat_index', 32)
        vulnerability_score = settlement_info['characteristics']['vulnerability_score']
        population = settlement_info['population']
        density = settlement_info['density_per_km2']
        
        # Calculate adjusted metrics based on settlement characteristics
        density_factor = min(2.0, density / 30000)  # Higher density = more heat retention
        vulnerability_factor = vulnerability_score / 10.0  # Normalize to 0-1 scale
        
        adjusted_temperature = base_temperature + (density_factor * 1.5) + (vulnerability_factor * 2.0)
        adjusted_heat_index = base_heat_index + (density_factor * 2.0) + (vulnerability_factor * 2.5)
        
        # Population at risk calculation
        heat_threshold = 35  # Critical heat index threshold
        if adjusted_heat_index >= heat_threshold:
            population_at_risk = population
        elif adjusted_heat_index >= 32:
            population_at_risk = int(population * 0.6)  # Vulnerable populations
        else:
            population_at_risk = int(population * 0.2)  # Most vulnerable only
        
        return {
            'base_temperature': round(base_temperature, 1),
            'adjusted_temperature': round(adjusted_temperature, 1),
            'base_heat_index': round(base_heat_index, 1),
            'adjusted_heat_index': round(adjusted_heat_index, 1),
            'temperature_increase': round(adjusted_temperature - base_temperature, 1),
            'heat_index_increase': round(adjusted_heat_index - base_heat_index, 1),
            'density_factor': round(density_factor, 2),
            'vulnerability_factor': round(vulnerability_factor, 2),
            'population_at_risk': population_at_risk,
            'risk_percentage': round((population_at_risk / population) * 100, 1),
            'adjusted_risk_score': min(10, vulnerability_score + (adjusted_heat_index - 30) * 0.5)
        }
    
    def _assess_heat_vulnerability(self, settlement_info: Dict, heat_data: Dict) -> Dict:
        """
        Assess overall heat vulnerability for settlement
        """
        characteristics = settlement_info['characteristics']
        risk_factors = settlement_info['heat_risk_factors']
        
        # Infrastructure vulnerability assessment
        infrastructure_score = 0
        if characteristics['water_access'] == 'Very limited':
            infrastructure_score += 3
        elif characteristics['water_access'] == 'Limited':
            infrastructure_score += 2
        
        if characteristics['electricity'] == 'Informal connections':
            infrastructure_score += 2
        elif characteristics['electricity'] == 'Partial coverage':
            infrastructure_score += 1
        
        if characteristics['drainage'] in ['Poor', 'Very poor']:
            infrastructure_score += 2
        elif characteristics['drainage'] == 'Flood-prone':
            infrastructure_score += 3
        
        # Risk factor assessment
        high_risk_factors = [
            'High building density', 'Poor ventilation', 'Limited green space',
            'Waste decomposition heat', 'High humidity retention'
        ]
        
        risk_factor_score = sum(1 for factor in risk_factors if factor in high_risk_factors)
        
        # Overall vulnerability calculation
        total_vulnerability = (
            characteristics['vulnerability_score'] * 0.4 +
            infrastructure_score * 0.3 +
            risk_factor_score * 0.3
        )
        
        # Determine vulnerability level
        if total_vulnerability >= 8:
            vulnerability_level = 'CRITICAL'
        elif total_vulnerability >= 6:
            vulnerability_level = 'HIGH'
        elif total_vulnerability >= 4:
            vulnerability_level = 'MEDIUM'
        else:
            vulnerability_level = 'LOW'
        
        return {
            'vulnerability_level': vulnerability_level,
            'total_vulnerability_score': round(total_vulnerability, 1),
            'infrastructure_vulnerability': infrastructure_score,
            'risk_factor_count': risk_factor_score,
            'priority_interventions': self._get_priority_interventions(
                characteristics, risk_factors, vulnerability_level
            ),
            'evacuation_difficulty': self._assess_evacuation_difficulty(settlement_info),
            'community_resilience': self._assess_community_resilience(settlement_info)
        }
    
    def _get_priority_interventions(self, characteristics: Dict, risk_factors: List[str], vulnerability_level: str) -> List[str]:
        """
        Determine priority interventions based on settlement characteristics
        """
        interventions = []
        
        if characteristics['water_access'] in ['Limited', 'Very limited']:
            interventions.append('Emergency water distribution points')
        
        if 'Poor ventilation' in risk_factors:
            interventions.append('Improve housing ventilation systems')
        
        if 'Limited green space' in risk_factors:
            interventions.append('Create community green spaces and shade structures')
        
        if characteristics['electricity'] == 'Informal connections':
            interventions.append('Establish reliable power for cooling systems')
        
        if vulnerability_level == 'CRITICAL':
            interventions.insert(0, 'Immediate emergency cooling center establishment')
        
        return interventions[:5]  # Return top 5 priorities
    
    def _assess_evacuation_difficulty(self, settlement_info: Dict) -> str:
        """
        Assess difficulty of evacuating settlement during extreme heat
        """
        density = settlement_info['density_per_km2']
        characteristics = settlement_info['characteristics']
        
        difficulty_score = 0
        
        if density > 50000:
            difficulty_score += 3
        elif density > 30000:
            difficulty_score += 2
        elif density > 20000:
            difficulty_score += 1
        
        if characteristics['drainage'] in ['Poor', 'Very poor', 'Flood-prone']:
            difficulty_score += 2
        
        if 'Steep terrain' in settlement_info.get('heat_risk_factors', []):
            difficulty_score += 2
        
        if difficulty_score >= 5:
            return 'VERY_DIFFICULT'
        elif difficulty_score >= 3:
            return 'DIFFICULT'
        elif difficulty_score >= 1:
            return 'MODERATE'
        else:
            return 'MANAGEABLE'
    
    def _assess_community_resilience(self, settlement_info: Dict) -> str:
        """
        Assess community's resilience to heat events
        """
        population = settlement_info['population']
        characteristics = settlement_info['characteristics']
        
        resilience_score = 5  # Start with baseline
        
        # Larger communities often have better informal support systems
        if population > 50000:
            resilience_score += 1
        elif population < 10000:
            resilience_score -= 1
        
        # Infrastructure affects resilience
        if characteristics['water_access'] == 'Improved':
            resilience_score += 2
        elif characteristics['water_access'] == 'Very limited':
            resilience_score -= 2
        
        if characteristics['electricity'] == 'Grid connected':
            resilience_score += 2
        elif characteristics['electricity'] == 'Informal connections':
            resilience_score -= 1
        
        if resilience_score >= 7:
            return 'HIGH'
        elif resilience_score >= 5:
            return 'MEDIUM'
        else:
            return 'LOW'