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
    print("Warning: AI service not available. Using mock food recommendations.")

food_recommendations_bp = Blueprint('food_recommendations', __name__)

@food_recommendations_bp.route('/', methods=['GET'])
@jwt_required()
def get_weather_food_recommendations():
    """Get weather-based food recommendations for user"""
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
        
        # Get health risks from weather analysis (optional)
        health_risks = None
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                health_risks = ai_service.analyze_weather_health_risks(weather_data, profile.to_dict())
            except Exception as e:
                print(f"Health risks analysis error: {e}")
        
        # Generate food recommendations using AI or fallback to mock
        profile_dict = profile.to_dict()
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                food_recommendations = ai_service.generate_weather_food_recommendations(
                    weather_data, profile_dict, health_risks
                )
            except Exception as e:
                print(f"AI service error: {e}")
                food_recommendations = get_mock_food_recommendations()
        else:
            food_recommendations = get_mock_food_recommendations()
        
        return jsonify({
            'food_recommendations': food_recommendations,
            'weather_data': {
                'location': weather_data.get('name', 'Unknown'),
                'temperature': weather_data.get('main', {}).get('temp', 0),
                'condition': weather_data.get('weather', [{}])[0].get('description', 'Unknown')
            }
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching food recommendations', 'error': str(e)}), 500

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

def get_mock_food_recommendations():
    """Get mock food recommendations as fallback"""
    return {
        "weather_context": {
            "temperature_category": "moderate",
            "humidity_category": "moderate",
            "seasonal_factors": ["mild weather", "good outdoor conditions"],
            "climate_zone": "temperate"
        },
        "foods_to_consume": [
            {
                "category": "Hydrating Foods",
                "foods": ["Watermelon", "Cucumber", "Celery", "Strawberries"],
                "benefits": "High water content helps maintain hydration in moderate weather",
                "serving_suggestions": "Enjoy as snacks or in salads"
            },
            {
                "category": "Seasonal Vegetables",
                "foods": ["Leafy greens", "Bell peppers", "Tomatoes", "Zucchini"],
                "benefits": "Rich in vitamins and minerals for overall health",
                "serving_suggestions": "Include in meals or as side dishes"
            }
        ],
        "foods_to_avoid": [
            {
                "category": "Heavy Foods",
                "foods": ["Fried foods", "Heavy cream sauces", "Processed meats"],
                "reasons": "Can cause sluggishness in moderate weather",
                "alternatives": ["Grilled lean proteins", "Light sauces", "Fresh vegetables"]
            }
        ],
        "hydration_recommendations": {
            "daily_intake": "8-10 glasses of water",
            "beverages": ["Water", "Herbal teas", "Coconut water"],
            "timing": "Throughout the day, especially before meals",
            "special_considerations": "Increase intake if active outdoors"
        },
        "meal_timing": {
            "breakfast": "Light and energizing meals",
            "lunch": "Balanced meals with protein and vegetables",
            "dinner": "Moderate portions, avoid heavy foods",
            "snacks": "Fresh fruits and nuts"
        },
        "nutrient_focus": {
            "primary_nutrients": ["Vitamin C", "Antioxidants", "Fiber"],
            "supplements": ["Multivitamin", "Omega-3"],
            "reasoning": "Support immune system and overall health in moderate weather"
        },
        "general_recommendations": [
            "Maintain regular meal times",
            "Include variety of colorful fruits and vegetables",
            "Stay hydrated throughout the day",
            "Choose fresh, seasonal ingredients",
            "Limit processed and sugary foods"
        ],
        "ai_model": "mock_model_v1.0",
        "generated_at": "2024-01-01T00:00:00Z"
    }
