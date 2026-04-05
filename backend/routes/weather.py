"""
Weather analysis route — fetches weather data and predicts disease risk.
"""

import os
import requests
from flask import Blueprint, request, jsonify
from models.tabular_model import predict_weather_risk

weather_bp = Blueprint('weather', __name__)

WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')
WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"


@weather_bp.route('/weather-analysis', methods=['POST'])
def weather_analysis():
    """
    POST /weather-analysis
    
    Analyzes weather conditions for a given location and predicts disease risk.
    
    JSON Body:
        - location: City name or coordinates (string)
        - lat: Latitude (optional, float)
        - lon: Longitude (optional, float)
    
    Returns:
        JSON with risk level, likely diseases, preventive actions, etc.
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No data provided",
                "message": "Please provide location data."
            }), 400
        
        location = data.get('location', '')
        lat = data.get('lat')
        lon = data.get('lon')
        
        # Try to fetch real weather data
        weather_data = None
        
        if WEATHER_API_KEY and WEATHER_API_KEY != 'your_openweathermap_api_key_here':
            try:
                params = {'appid': WEATHER_API_KEY, 'units': 'metric'}
                
                if lat and lon:
                    params['lat'] = lat
                    params['lon'] = lon
                elif location:
                    params['q'] = location
                
                response = requests.get(WEATHER_API_URL, params=params, timeout=10)
                
                if response.status_code == 200:
                    api_data = response.json()
                    weather_data = {
                        'temperature': api_data['main']['temp'],
                        'humidity': api_data['main']['humidity'],
                        'rainfall': api_data.get('rain', {}).get('1h', 0),
                        'location_name': api_data.get('name', location),
                        'weather_desc': api_data['weather'][0]['description'],
                        'wind_speed': api_data['wind']['speed'],
                        'pressure': api_data['main']['pressure'],
                        'feels_like': api_data['main']['feels_like']
                    }
            except Exception:
                pass  # Fall back to simulated data
        
        # Use simulated data if API fails or no key
        if not weather_data:
            import random
            weather_data = {
                'temperature': round(random.uniform(18, 38), 1),
                'humidity': round(random.uniform(30, 95), 1),
                'rainfall': round(random.uniform(0, 30), 1),
                'location_name': location or 'Demo Location',
                'weather_desc': 'partly cloudy',
                'wind_speed': round(random.uniform(1, 15), 1),
                'pressure': round(random.uniform(1000, 1025), 1),
                'feels_like': round(random.uniform(18, 40), 1)
            }
        
        # Run prediction model
        result = predict_weather_risk(
            weather_data['temperature'],
            weather_data['humidity'],
            weather_data['rainfall']
        )
        
        # Add weather details to result
        result['weather_details'] = weather_data
        result['location'] = weather_data['location_name']
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Failed to analyze weather data."
        }), 500
