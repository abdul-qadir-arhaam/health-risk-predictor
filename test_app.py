#!/usr/bin/env python3
"""
Comprehensive testing script for Health App
Tests all backend features and API endpoints
"""

import os
import sys
import requests
import json
import time
from datetime import datetime

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

class HealthAppTester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.auth_token = None
        self.user_id = None
        self.test_results = []
        
    def log_test(self, test_name, success, message=""):
        """Log test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        self.test_results.append({
            'test': test_name,
            'success': success,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
        print(f"{status} {test_name}: {message}")
        
    def test_health_check(self):
        """Test API health check endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/api/health")
            if response.status_code == 200:
                data = response.json()
                self.log_test("Health Check", True, f"API is running - {data.get('message', '')}")
                return True
            else:
                self.log_test("Health Check", False, f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Health Check", False, f"Connection error: {str(e)}")
            return False
    
    def test_user_registration(self):
        """Test user registration"""
        try:
            test_user = {
                "email": f"test_{int(time.time())}@example.com",
                "password": "testpassword123",
                "first_name": "Test",
                "last_name": "User"
            }
            
            response = self.session.post(f"{self.base_url}/api/auth/signup", json=test_user)
            
            if response.status_code == 201:
                data = response.json()
                self.auth_token = data.get('access_token')
                self.user_id = data.get('user', {}).get('id')
                self.session.headers.update({'Authorization': f'Bearer {self.auth_token}'})
                self.log_test("User Registration", True, f"User created with ID: {self.user_id}")
                return True
            else:
                self.log_test("User Registration", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_test("User Registration", False, f"Error: {str(e)}")
            return False
    
    def test_user_login(self):
        """Test user login"""
        try:
            login_data = {
                "email": "test@example.com",
                "password": "testpassword123"
            }
            
            response = self.session.post(f"{self.base_url}/api/auth/login", json=login_data)
            
            if response.status_code == 200:
                data = response.json()
                self.auth_token = data.get('access_token')
                self.user_id = data.get('user', {}).get('id')
                self.session.headers.update({'Authorization': f'Bearer {self.auth_token}'})
                self.log_test("User Login", True, f"Logged in successfully")
                return True
            else:
                self.log_test("User Login", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("User Login", False, f"Error: {str(e)}")
            return False
    
    def test_profile_management(self):
        """Test profile creation and updates"""
        try:
            # Test profile creation
            profile_data = {
                "gender": "male",
                "date_of_birth": "1990-05-15",
                "weight": 75.0,
                "height": 175.0,
                "activity_level": "moderately_active",
                "diet_type": "omnivore",
                "sleep_pattern": "good",
                "smoking_habit": "never",
                "drinking_habit": "occasional",
                "city": "Test City",
                "country": "Test Country",
                "latitude": 40.7128,
                "longitude": -74.0060
            }
            
            response = self.session.put(f"{self.base_url}/api/profile", json=profile_data)
            
            if response.status_code == 200:
                self.log_test("Profile Creation", True, "Profile created successfully")
                
                # Test profile retrieval
                response = self.session.get(f"{self.base_url}/api/profile")
                if response.status_code == 200:
                    self.log_test("Profile Retrieval", True, "Profile retrieved successfully")
                    return True
                else:
                    self.log_test("Profile Retrieval", False, f"Status: {response.status_code}")
                    return False
            else:
                self.log_test("Profile Creation", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Profile Management", False, f"Error: {str(e)}")
            return False
    
    def test_lab_results(self):
        """Test lab results functionality"""
        try:
            lab_data = {
                "cholesterol": 200.0,
                "hdl_cholesterol": 50.0,
                "ldl_cholesterol": 120.0,
                "glucose": 95.0,
                "systolic_bp": 120,
                "diastolic_bp": 80,
                "heart_rate": 70,
                "stress_level": "moderate",
                "energy_level": "high",
                "sleep_quality": "good",
                "sleep_duration": 7.5
            }
            
            response = self.session.post(f"{self.base_url}/api/profile/labs", json=lab_data)
            
            if response.status_code == 201:
                self.log_test("Lab Results", True, "Lab results added successfully")
                return True
            else:
                self.log_test("Lab Results", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Lab Results", False, f"Error: {str(e)}")
            return False
    
    def test_health_prediction(self):
        """Test AI health prediction"""
        try:
            response = self.session.post(f"{self.base_url}/api/predict")
            
            if response.status_code == 201:
                data = response.json()
                prediction = data.get('prediction', {})
                self.log_test("Health Prediction", True, 
                    f"Health Score: {prediction.get('health_score')}, "
                    f"Lifestyle Score: {prediction.get('lifestyle_score')}")
                return True
            else:
                self.log_test("Health Prediction", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Health Prediction", False, f"Error: {str(e)}")
            return False
    
    def test_weather_integration(self):
        """Test weather health risks"""
        try:
            response = self.session.get(f"{self.base_url}/api/weather")
            
            if response.status_code == 200:
                data = response.json()
                weather_data = data.get('weather_data', {})
                self.log_test("Weather Integration", True, 
                    f"Weather data retrieved for {weather_data.get('name', 'Unknown location')}")
                return True
            else:
                self.log_test("Weather Integration", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Weather Integration", False, f"Error: {str(e)}")
            return False
    
    def test_community_comparison(self):
        """Test community comparison feature"""
        try:
            response = self.session.get(f"{self.base_url}/api/community")
            
            if response.status_code == 200:
                data = response.json()
                comparison = data.get('community_comparison', {})
                overall = comparison.get('overall', {})
                self.log_test("Community Comparison", True, 
                    f"Better than {overall.get('better_than_percentage', 0)}% of users")
                return True
            else:
                self.log_test("Community Comparison", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Community Comparison", False, f"Error: {str(e)}")
            return False
    
    def test_recipe_generation(self):
        """Test AI recipe generation"""
        try:
            recipe_data = {
                "ingredients": ["chicken", "broccoli", "rice", "olive oil", "garlic"]
            }
            
            response = self.session.post(f"{self.base_url}/api/recipe", json=recipe_data)
            
            if response.status_code == 201:
                data = response.json()
                recipe = data.get('recipe', {})
                self.log_test("Recipe Generation", True, f"Recipe generated: {recipe.get('title', 'Unknown')}")
                return True
            else:
                self.log_test("Recipe Generation", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Recipe Generation", False, f"Error: {str(e)}")
            return False
    
    def test_diet_plan_generation(self):
        """Test AI diet plan generation"""
        try:
            diet_data = {
                "goal": "lose_weight",
                "duration": 4,
                "target_weight": 70.0,
                "weight_change_per_week": 0.5
            }
            
            response = self.session.post(f"{self.base_url}/api/diet", json=diet_data)
            
            if response.status_code == 201:
                data = response.json()
                diet_plan = data.get('diet_plan', {})
                self.log_test("Diet Plan Generation", True, f"Diet plan generated: {diet_plan.get('name', 'Unknown')}")
                return True
            else:
                self.log_test("Diet Plan Generation", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Diet Plan Generation", False, f"Error: {str(e)}")
            return False
    
    def test_prediction_history(self):
        """Test prediction history retrieval"""
        try:
            response = self.session.get(f"{self.base_url}/api/predict/history")
            
            if response.status_code == 200:
                data = response.json()
                predictions = data.get('predictions', [])
                self.log_test("Prediction History", True, f"Retrieved {len(predictions)} predictions")
                return True
            else:
                self.log_test("Prediction History", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Prediction History", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🧪 Health App Comprehensive Testing")
        print("=" * 50)
        
        # Test API health
        if not self.test_health_check():
            print("\n❌ API is not running. Please start the backend server first.")
            return False
        
        print("\n🔐 Testing Authentication...")
        # Try login first, if fails try registration
        if not self.test_user_login():
            print("Login failed, trying registration...")
            if not self.test_user_registration():
                print("❌ Authentication tests failed!")
                return False
        
        print("\n👤 Testing Profile Management...")
        self.test_profile_management()
        self.test_lab_results()
        
        print("\n🤖 Testing AI Features...")
        self.test_health_prediction()
        self.test_recipe_generation()
        self.test_diet_plan_generation()
        
        print("\n🌦️ Testing External Integrations...")
        self.test_weather_integration()
        self.test_community_comparison()
        
        print("\n📊 Testing Data Retrieval...")
        self.test_prediction_history()
        
        # Summary
        print("\n" + "=" * 50)
        print("📋 TEST SUMMARY")
        print("=" * 50)
        
        passed = sum(1 for result in self.test_results if result['success'])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        if passed == total:
            print("\n🎉 All tests passed! The application is working correctly.")
        else:
            print(f"\n⚠️  {total - passed} tests failed. Please check the issues above.")
        
        return passed == total

def main():
    """Main function"""
    tester = HealthAppTester()
    success = tester.run_all_tests()
    
    # Save test results
    with open('test_results.json', 'w') as f:
        json.dump(tester.test_results, f, indent=2)
    
    print(f"\n📄 Test results saved to test_results.json")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())


