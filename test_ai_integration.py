#!/usr/bin/env python3
"""
Test AI integration with DeepSeek v3.1 via OpenRouter
"""

import os
import sys
from dotenv import load_dotenv

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_ai_integration():
    """Test AI service integration"""
    load_dotenv('backend/.env')
    
    print("Testing AI Integration with DeepSeek v3.1...")
    print("=" * 50)
    
    # Check if API key is set
    api_key = os.getenv('OPENROUTER_API_KEY')
    if not api_key or api_key == 'your_openrouter_api_key_here':
        print("❌ OPENROUTER_API_KEY not set in environment")
        print("   Please set your OpenRouter API key in backend/.env")
        return False
    
    print(f"✅ API Key found: {api_key[:20]}...")
    
    try:
        from backend.services.ai_service import ai_service
        print("✅ AI service imported successfully")
        
        # Test with sample data
        sample_profile = {
            'age': 30,
            'gender': 'male',
            'weight': 75,
            'height': 175,
            'bmi': 24.5,
            'activity_level': 'moderately_active',
            'diet_type': 'omnivore',
            'sleep_pattern': 'good',
            'smoking_habit': 'never',
            'drinking_habit': 'occasional'
        }
        
        sample_lab = {
            'cholesterol': 200,
            'hdl_cholesterol': 50,
            'ldl_cholesterol': 120,
            'glucose': 90,
            'systolic_bp': 120,
            'diastolic_bp': 80,
            'heart_rate': 70
        }
        
        print("\n🧠 Testing Health Prediction...")
        prediction = ai_service.generate_health_prediction(sample_profile, sample_lab)
        print(f"✅ Health Score: {prediction['health_score']}")
        print(f"✅ Lifestyle Score: {prediction['lifestyle_score']}")
        print(f"✅ AI Model: {prediction['ai_model']}")
        
        print("\n🍽️ Testing Diet Plan Generation...")
        diet_preferences = {
            'goal': 'lose_weight',
            'duration': 4,
            'dietary_restrictions': ['vegetarian'],
            'allergies': ['nuts']
        }
        diet_plan = ai_service.generate_diet_plan(sample_profile, diet_preferences)
        print(f"✅ Daily Calories: {diet_plan['daily_calories']}")
        print(f"✅ Meal Plan Days: {len(diet_plan['meal_plan'])}")
        
        print("\n👨‍🍳 Testing Recipe Generation...")
        ingredients = ['chicken', 'rice', 'vegetables', 'garlic']
        recipe = ai_service.generate_recipe(ingredients, {'meal_type': 'dinner'})
        print(f"✅ Recipe Title: {recipe['title']}")
        print(f"✅ Prep Time: {recipe['prep_time']} minutes")
        
        print("\n🌤️ Testing Weather Health Analysis...")
        weather_data = {
            'main': {'temp': 25, 'humidity': 70, 'pressure': 1013},
            'wind': {'speed': 5},
            'weather': [{'description': 'partly cloudy'}],
            'name': 'Test City'
        }
        weather_analysis = ai_service.analyze_weather_health_risks(weather_data, sample_profile)
        print(f"✅ Overall Risk Level: {weather_analysis['overall_risk_level']}")
        print(f"✅ Recommendations: {len(weather_analysis['recommendations'])}")
        
        print("\n🎉 All AI tests passed successfully!")
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import AI service: {e}")
        return False
    except Exception as e:
        print(f"❌ AI test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_ai_integration()
    if success:
        print("\n✅ AI Integration is working correctly!")
        print("   Your health app now uses real AI instead of mock data.")
    else:
        print("\n❌ AI Integration needs attention.")
        print("   Check your OpenRouter API key and try again.")
