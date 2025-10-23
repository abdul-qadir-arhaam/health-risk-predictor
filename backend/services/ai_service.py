import os
import json
import requests
from typing import Dict, List, Any, Optional
from datetime import datetime

class DeepSeekAIService:
    """AI Service using DeepSeek v3.1 via OpenRouter"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENROUTER_API_KEY')
        self.base_url = "https://openrouter.ai/api/v1"
        self.model = "deepseek/deepseek-chat"  # DeepSeek v3.1 model
        
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable is required")
    
    def _make_request(self, messages: List[Dict], temperature: float = 0.7, max_tokens: int = 2000) -> Dict:
        """Make request to OpenRouter API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",  # Optional: for tracking
            "X-Title": "Health App AI Service"  # Optional: for tracking
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"AI API request failed: {str(e)}")
    
    def generate_health_prediction(self, profile_data: Dict, lab_data: Optional[Dict] = None) -> Dict:
        """Generate AI-powered health risk prediction"""
        
        # Prepare context data
        context = f"""
        User Profile:
        - Age: {profile_data.get('age', 'Unknown')}
        - Gender: {profile_data.get('gender', 'Unknown')}
        - Weight: {profile_data.get('weight', 'Unknown')} kg
        - Height: {profile_data.get('height', 'Unknown')} cm
        - BMI: {profile_data.get('bmi', 'Unknown')}
        - Activity Level: {profile_data.get('activity_level', 'Unknown')}
        - Diet Type: {profile_data.get('diet_type', 'Unknown')}
        - Sleep Pattern: {profile_data.get('sleep_pattern', 'Unknown')}
        - Smoking Habit: {profile_data.get('smoking_habit', 'Unknown')}
        - Drinking Habit: {profile_data.get('drinking_habit', 'Unknown')}
        """
        
        if lab_data:
            context += f"""
        Lab Results:
        - Cholesterol: {lab_data.get('cholesterol', 'Unknown')} mg/dL
        - HDL Cholesterol: {lab_data.get('hdl_cholesterol', 'Unknown')} mg/dL
        - LDL Cholesterol: {lab_data.get('ldl_cholesterol', 'Unknown')} mg/dL
        - Glucose: {lab_data.get('glucose', 'Unknown')} mg/dL
        - HbA1c: {lab_data.get('hba1c', 'Unknown')}%
        - Blood Pressure: {lab_data.get('systolic_bp', 'Unknown')}/{lab_data.get('diastolic_bp', 'Unknown')} mmHg
        - Heart Rate: {lab_data.get('heart_rate', 'Unknown')} bpm
        """
        
        messages = [
            {
                "role": "system",
                "content": """You are an expert medical AI assistant specializing in health risk assessment. 
                Analyze the provided user profile and lab data to generate a comprehensive health prediction.
                
                Return your response as a JSON object with the following structure:
                {
                    "health_score": <integer 0-100>,
                    "lifestyle_score": <integer 0-100>,
                    "risks": {
                        "heart": "<low/medium/high>",
                        "diabetes": "<low/medium/high>",
                        "obesity": "<low/medium/high>"
                    },
                    "heart_disease_percentage": <float 0-100>,
                    "diabetes_percentage": <float 0-100>,
                    "obesity_percentage": <float 0-100>,
                    "tips": ["<tip1>", "<tip2>", "<tip3>", "<tip4>", "<tip5>"],
                    "confidence": <float 0-1>,
                    "analysis_summary": "<detailed analysis>"
                }
                
                Base your assessment on medical knowledge and provide realistic, evidence-based predictions."""
            },
            {
                "role": "user",
                "content": f"Please analyze this user's health profile and provide a comprehensive risk assessment:\n\n{context}"
            }
        ]
        
        response = self._make_request(messages, temperature=0.3)
        
        try:
            # Extract JSON from response
            content = response['choices'][0]['message']['content']
            # Remove any markdown formatting
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            prediction = json.loads(content)
            prediction['ai_model'] = 'deepseek-v3.1'
            prediction['generated_at'] = datetime.utcnow().isoformat()
            
            return prediction
            
        except (json.JSONDecodeError, KeyError) as e:
            raise Exception(f"Failed to parse AI response: {str(e)}")
    
    def generate_diet_plan(self, profile_data: Dict, preferences: Dict) -> Dict:
        """Generate AI-powered personalized diet plan"""
        
        context = f"""
        User Profile:
        - Age: {profile_data.get('age', 'Unknown')}
        - Gender: {profile_data.get('gender', 'Unknown')}
        - Weight: {profile_data.get('weight', 'Unknown')} kg
        - Height: {profile_data.get('height', 'Unknown')} cm
        - BMI: {profile_data.get('bmi', 'Unknown')}
        - Activity Level: {profile_data.get('activity_level', 'Unknown')}
        - Diet Type: {profile_data.get('diet_type', 'Unknown')}
        
        Diet Preferences:
        - Goal: {preferences.get('goal', 'Unknown')}
        - Duration: {preferences.get('duration', 'Unknown')} weeks
        - Target Weight: {preferences.get('target_weight', 'Unknown')} kg
        - Dietary Preference: {preferences.get('dietary_preference', 'non_vegetarian')}
        - Dietary Restrictions: {preferences.get('dietary_restrictions', [])}
        - Allergies: {preferences.get('allergies', [])}
        - Disliked Foods: {preferences.get('disliked_foods', [])}
        """
        
        messages = [
            {
                "role": "system",
                "content": """You are an expert nutritionist AI assistant. Create personalized diet plans based on user profiles and preferences.
                
                IMPORTANT: Pay special attention to the dietary preference:
                - If "vegetarian": Use only plant-based proteins (beans, lentils, tofu, tempeh, quinoa, nuts, seeds)
                - If "non_vegetarian": Include both plant and animal proteins (meat, fish, poultry, eggs, dairy)
                
                Return your response as a JSON object with this structure:
                {
                    "daily_calories": <integer>,
                    "daily_protein": <float>,
                    "daily_carbs": <float>,
                    "daily_fat": <float>,
                    "meal_plan": [
                        {
                            "day": 1,
                            "meals": {
                                "breakfast": {"name": "<meal_name>", "calories": <int>, "description": "<description>"},
                                "lunch": {"name": "<meal_name>", "calories": <int>, "description": "<description>"},
                                "dinner": {"name": "<meal_name>", "calories": <int>, "description": "<description>"},
                                "snacks": {"name": "<snack_name>", "calories": <int>, "description": "<description>"}
                            },
                            "total_calories": <int>
                        }
                    ],
                    "recommendations": ["<rec1>", "<rec2>", "<rec3>", "<rec4>", "<rec5>"],
                    "nutritional_notes": "<detailed notes>"
                }
                
                Create a 7-day meal plan with realistic, healthy meals appropriate for the user's goals, dietary preference, and restrictions."""
            },
            {
                "role": "user",
                "content": f"Create a personalized diet plan:\n\n{context}"
            }
        ]
        
        response = self._make_request(messages, temperature=0.4)
        
        try:
            content = response['choices'][0]['message']['content']
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            diet_plan = json.loads(content)
            diet_plan['ai_model'] = 'deepseek-v3.1'
            diet_plan['generated_at'] = datetime.utcnow().isoformat()
            
            return diet_plan
            
        except (json.JSONDecodeError, KeyError) as e:
            raise Exception(f"Failed to parse AI response: {str(e)}")
    
    def generate_recipe(self, ingredients: List[str], preferences: Dict = None) -> Dict:
        """Generate AI-powered recipe from ingredients"""
        
        context = f"""
        Available Ingredients: {', '.join(ingredients)}
        
        Preferences:
        - Meal Type: {preferences.get('meal_type', 'any') if preferences else 'any'}
        - Difficulty: {preferences.get('difficulty', 'any') if preferences else 'any'}
        - Servings: {preferences.get('servings', '2-4') if preferences else '2-4'}
        - Dietary Restrictions: {preferences.get('dietary_restrictions', []) if preferences else []}
        """
        
        messages = [
            {
                "role": "system",
                "content": """You are an expert chef AI assistant. Create delicious, healthy recipes using the provided ingredients.
                
                Return your response as a JSON object with this structure:
                {
                    "title": "<recipe_title>",
                    "description": "<recipe_description>",
                    "ingredients": [
                        {"name": "<ingredient>", "quantity": "<amount>", "unit": "<unit>"}
                    ],
                    "instructions": ["<step1>", "<step2>", "<step3>", "<step4>", "<step5>"],
                    "prep_time": <minutes>,
                    "cook_time": <minutes>,
                    "servings": <number>,
                    "difficulty": "<easy/medium/hard>",
                    "meal_type": "<breakfast/lunch/dinner/snack>",
                    "nutrition": {
                        "calories": <int>,
                        "protein": <float>,
                        "carbohydrates": <float>,
                        "fat": <float>,
                        "fiber": <float>,
                        "sugar": <float>,
                        "sodium": <int>
                    },
                    "health_tags": ["<tag1>", "<tag2>", "<tag3>"],
                    "tips": ["<tip1>", "<tip2>"]
                }
                
                Create a creative, healthy recipe that uses the provided ingredients effectively."""
            },
            {
                "role": "user",
                "content": f"Create a recipe using these ingredients:\n\n{context}"
            }
        ]
        
        response = self._make_request(messages, temperature=0.6)
        
        try:
            content = response['choices'][0]['message']['content']
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            recipe = json.loads(content)
            recipe['ai_model'] = 'deepseek-v3.1'
            recipe['generated_at'] = datetime.utcnow().isoformat()
            
            return recipe
            
        except (json.JSONDecodeError, KeyError) as e:
            raise Exception(f"Failed to parse AI response: {str(e)}")
    
    def analyze_weather_health_risks(self, weather_data: Dict, profile_data: Dict) -> Dict:
        """Analyze weather-based health risks"""
        
        context = f"""
        Weather Data:
        - Temperature: {weather_data.get('main', {}).get('temp', 'Unknown')}°C
        - Humidity: {weather_data.get('main', {}).get('humidity', 'Unknown')}%
        - Pressure: {weather_data.get('main', {}).get('pressure', 'Unknown')} hPa
        - Wind Speed: {weather_data.get('wind', {}).get('speed', 'Unknown')} m/s
        - Weather Condition: {weather_data.get('weather', [{}])[0].get('description', 'Unknown')}
        - Location: {weather_data.get('name', 'Unknown')}
        
        User Profile:
        - Age: {profile_data.get('age', 'Unknown')}
        - Activity Level: {profile_data.get('activity_level', 'Unknown')}
        - Health Conditions: {profile_data.get('health_conditions', [])}
        """
        
        messages = [
            {
                "role": "system",
                "content": """You are an expert environmental health AI assistant. Analyze weather conditions and assess health risks.
                
                Return your response as a JSON object with this structure:
                {
                    "weather_summary": {
                        "temperature": <float>,
                        "humidity": <int>,
                        "condition": "<condition>",
                        "wind_speed": <float>
                    },
                    "risks": [
                        {
                            "type": "<risk_type>",
                            "level": "<low/medium/high>",
                            "message": "<risk_description>",
                            "affected_conditions": ["<condition1>", "<condition2>"]
                        }
                    ],
                    "recommendations": ["<rec1>", "<rec2>", "<rec3>", "<rec4>", "<rec5>"],
                    "overall_risk_level": "<low/medium/high>",
                    "activity_recommendations": ["<activity1>", "<activity2>"]
                }
                
                Consider factors like temperature extremes, humidity, air quality, and weather patterns that could affect health."""
            },
            {
                "role": "user",
                "content": f"Analyze these weather conditions for health risks:\n\n{context}"
            }
        ]
        
        response = self._make_request(messages, temperature=0.3)
        
        try:
            content = response['choices'][0]['message']['content']
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            analysis = json.loads(content)
            analysis['ai_model'] = 'deepseek-v3.1'
            analysis['generated_at'] = datetime.utcnow().isoformat()
            
            return analysis
            
        except (json.JSONDecodeError, KeyError) as e:
            raise Exception(f"Failed to parse AI response: {str(e)}")
    
    def generate_weather_food_recommendations(self, weather_data: Dict, profile_data: Dict, health_risks: Dict = None) -> Dict:
        """Generate weather-based food recommendations using AI"""
        
        context = f"""
        Weather Data:
        - Temperature: {weather_data.get('main', {}).get('temp', 'Unknown')}°C
        - Humidity: {weather_data.get('main', {}).get('humidity', 'Unknown')}%
        - Pressure: {weather_data.get('main', {}).get('pressure', 'Unknown')} hPa
        - Wind Speed: {weather_data.get('wind', {}).get('speed', 'Unknown')} m/s
        - Weather Condition: {weather_data.get('weather', [{}])[0].get('description', 'Unknown')}
        - Location: {weather_data.get('name', 'Unknown')}
        
        User Profile:
        - Age: {profile_data.get('age', 'Unknown')}
        - Gender: {profile_data.get('gender', 'Unknown')}
        - Weight: {profile_data.get('weight', 'Unknown')} kg
        - Height: {profile_data.get('height', 'Unknown')} cm
        - BMI: {profile_data.get('bmi', 'Unknown')}
        - Activity Level: {profile_data.get('activity_level', 'Unknown')}
        - Diet Type: {profile_data.get('diet_type', 'Unknown')}
        - Health Conditions: {profile_data.get('health_conditions', [])}
        - Allergies: {profile_data.get('allergies', [])}
        
        Health Risks (if available):
        {json.dumps(health_risks, indent=2) if health_risks else 'No specific health risks identified'}
        """
        
        messages = [
            {
                "role": "system",
                "content": """You are an expert nutritionist and environmental health AI assistant. Provide personalized food recommendations based on weather conditions, climate, and health risks.
                
                Consider these factors:
                1. Temperature extremes (hot/cold weather)
                2. Humidity levels (high/low humidity)
                3. Seasonal weather patterns
                4. Regional climate characteristics
                5. User's health conditions and risks
                6. Dietary preferences and restrictions
                
                Return your response as a JSON object with this structure:
                {
                    "weather_context": {
                        "temperature_category": "<cold/moderate/hot/extreme>",
                        "humidity_category": "<low/moderate/high>",
                        "seasonal_factors": ["<factor1>", "<factor2>"],
                        "climate_zone": "<tropical/temperate/continental/arctic>"
                    },
                    "foods_to_consume": [
                        {
                            "category": "<category_name>",
                            "foods": ["<food1>", "<food2>", "<food3>"],
                            "benefits": "<why these foods are beneficial for current weather>",
                            "serving_suggestions": "<how to consume these foods>"
                        }
                    ],
                    "foods_to_avoid": [
                        {
                            "category": "<category_name>",
                            "foods": ["<food1>", "<food2>", "<food3>"],
                            "reasons": "<why these foods should be avoided in current weather>",
                            "alternatives": ["<alternative1>", "<alternative2>"]
                        }
                    ],
                    "hydration_recommendations": {
                        "daily_intake": "<amount>",
                        "beverages": ["<beverage1>", "<beverage2>"],
                        "timing": "<when to drink>",
                        "special_considerations": "<any special notes>"
                    },
                    "meal_timing": {
                        "breakfast": "<recommendations>",
                        "lunch": "<recommendations>",
                        "dinner": "<recommendations>",
                        "snacks": "<recommendations>"
                    },
                    "nutrient_focus": {
                        "primary_nutrients": ["<nutrient1>", "<nutrient2>"],
                        "supplements": ["<supplement1>", "<supplement2>"],
                        "reasoning": "<why these nutrients are important for current weather>"
                    },
                    "general_recommendations": ["<rec1>", "<rec2>", "<rec3>", "<rec4>", "<rec5>"]
                }
                
                Provide specific, actionable food recommendations that help the user adapt their diet to current weather conditions and health risks."""
            },
            {
                "role": "user",
                "content": f"Provide weather-based food recommendations:\n\n{context}"
            }
        ]
        
        response = self._make_request(messages, temperature=0.4)
        
        try:
            content = response['choices'][0]['message']['content']
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            recommendations = json.loads(content)
            recommendations['ai_model'] = 'deepseek-v3.1'
            recommendations['generated_at'] = datetime.utcnow().isoformat()
            
            return recommendations
            
        except (json.JSONDecodeError, KeyError) as e:
            raise Exception(f"Failed to parse AI response: {str(e)}")

# Global instance
ai_service = DeepSeekAIService()
