from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
import os
import requests

# Import AI service
try:
    from services.ai_service import ai_service
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("Warning: AI service not available. Using mock weather analysis.")

weather_bp = Blueprint('weather', __name__)

@weather_bp.route('/cities', methods=['GET'])
@jwt_required()
def search_cities():
    """Search for cities using OpenWeatherMap API"""
    try:
        query = request.args.get('q', '')
        lat = request.args.get('lat', type=float)
        lon = request.args.get('lon', type=float)
        limit = request.args.get('limit', 10, type=int)
        
        api_key = os.getenv('OPENWEATHERMAP_API_KEY')
        if not api_key:
            return jsonify({'message': 'Weather API not configured'}), 500
        
        # Check if this is a reverse geocoding request (coordinates provided)
        if lat is not None and lon is not None:
            # Reverse geocoding - get city from coordinates
            url = f"http://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lon}&limit={limit}&appid={api_key}"
        elif query and len(query) >= 2:
            # Forward geocoding - search by city name
            url = f"http://api.openweathermap.org/geo/1.0/direct?q={query}&limit={limit}&appid={api_key}"
        else:
            return jsonify({'cities': []}), 200
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            cities_data = response.json()
            
            cities = []
            for city in cities_data:
                cities.append({
                    'name': city.get('name', ''),
                    'country': city.get('country', ''),
                    'state': city.get('state', ''),
                    'lat': city.get('lat', 0),
                    'lon': city.get('lon', 0),
                    'display_name': f"{city.get('name', '')}, {city.get('state', '')}, {city.get('country', '')}".strip(', ')
                })
            
            return jsonify({'cities': cities}), 200
            
        except requests.exceptions.RequestException as e:
            print(f"City search API error: {e}")
            return jsonify({'message': 'Failed to search cities', 'error': str(e)}), 500
        
    except Exception as e:
        return jsonify({'message': 'Error searching cities', 'error': str(e)}), 500

@weather_bp.route('/', methods=['GET'])
@jwt_required()
def get_weather_health_risks():
    """Get weather-based health risks for user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Get user profile with location
        profile = Profile.query.filter_by(user_id=user_id).first()
        if not profile:
            return jsonify({'message': 'Profile not found'}), 404
        
        # Get real weather data or fallback to mock
        weather_data = get_real_weather_data(profile) if os.getenv('OPENWEATHERMAP_API_KEY') else get_mock_weather_data()
        
        # Analyze weather health risks using AI or fallback to mock
        profile_dict = profile.to_dict()
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                health_analysis = ai_service.analyze_weather_health_risks(weather_data, profile_dict)
            except Exception as e:
                print(f"AI service error: {e}")
                health_analysis = get_mock_health_analysis()
        else:
            health_analysis = get_mock_health_analysis()
        
        # Enhance weather data with more details
        enhanced_weather_data = enhance_weather_data(weather_data)
        
        return jsonify({
            'weather_data': enhanced_weather_data,
            'health_analysis': health_analysis
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching weather health risks', 'error': str(e)}), 500

def get_real_weather_data(profile):
    """Get real weather data from OpenWeatherMap API"""
    api_key = os.getenv('OPENWEATHERMAP_API_KEY')
    
    # Use city/country or coordinates
    if profile.latitude and profile.longitude:
        url = f"http://api.openweathermap.org/data/2.5/weather?lat={profile.latitude}&lon={profile.longitude}&appid={api_key}&units=metric"
    elif profile.city and profile.country:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={profile.city},{profile.country}&appid={api_key}&units=metric"
    else:
        # Fallback to default location
        url = f"http://api.openweathermap.org/data/2.5/weather?q=London,UK&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Weather API error: {e}")
        return get_mock_weather_data()

def get_mock_weather_data():
    """Get mock weather data as fallback"""
    return {
        'weather': [{'main': 'Clear', 'description': 'Clear sky'}],
        'main': {
            'temp': 22.5,
            'feels_like': 24.1,
            'humidity': 65,
            'pressure': 1013
        },
        'wind': {
            'speed': 3.2,
            'deg': 180
        },
        'name': 'Test City'
    }

def enhance_weather_data(weather_data):
    """Enhance weather data with additional parameters and formatting"""
    try:
        main = weather_data.get('main', {})
        weather = weather_data.get('weather', [{}])[0]
        wind = weather_data.get('wind', {})
        sys_data = weather_data.get('sys', {})
        
        enhanced = {
            'location': {
                'name': weather_data.get('name', 'Unknown'),
                'country': sys_data.get('country', 'Unknown'),
                'timezone': weather_data.get('timezone', 0)
            },
            'current_weather': {
                'temperature': {
                    'current': round(main.get('temp', 0), 1),
                    'feels_like': round(main.get('feels_like', 0), 1),
                    'min': round(main.get('temp_min', 0), 1),
                    'max': round(main.get('temp_max', 0), 1),
                    'unit': '°C'
                },
                'humidity': {
                    'value': main.get('humidity', 0),
                    'unit': '%'
                },
                'pressure': {
                    'value': main.get('pressure', 0),
                    'unit': 'hPa'
                },
                'visibility': {
                    'value': weather_data.get('visibility', 0) / 1000,  # Convert to km
                    'unit': 'km'
                },
                'uv_index': weather_data.get('uvi', 0),
                'condition': {
                    'main': weather.get('main', 'Unknown'),
                    'description': weather.get('description', 'Unknown'),
                    'icon': weather.get('icon', '01d')
                }
            },
            'wind': {
                'speed': {
                    'value': wind.get('speed', 0),
                    'unit': 'm/s'
                },
                'direction': {
                    'degrees': wind.get('deg', 0),
                    'direction': get_wind_direction(wind.get('deg', 0))
                },
                'gust': wind.get('gust', 0)
            },
            'sun': {
                'sunrise': sys_data.get('sunrise', 0),
                'sunset': sys_data.get('sunset', 0)
            },
            'clouds': {
                'coverage': weather_data.get('clouds', {}).get('all', 0),
                'unit': '%'
            },
            'timestamp': weather_data.get('dt', 0),
            'raw_data': weather_data  # Keep original for debugging
        }
        
        return enhanced
        
    except Exception as e:
        print(f"Error enhancing weather data: {e}")
        return weather_data

def get_wind_direction(degrees):
    """Convert wind degrees to direction"""
    directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 
                  'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
    index = round(degrees / 22.5) % 16
    return directions[index]

def get_mock_health_analysis():
    """Get mock health analysis as fallback"""
    return {
        'weather_summary': {
            'temperature': 22.5,
            'humidity': 65,
            'condition': 'clear',
            'wind_speed': 3.2
        },
        'risks': [
            {
                'type': 'general',
                'level': 'low',
                'message': 'Weather conditions are favorable for outdoor activities'
            }
        ],
        'recommendations': [
            'Stay hydrated',
            'Wear appropriate clothing',
            'Enjoy outdoor activities'
        ],
        'overall_risk_level': 'low'
    }
