#!/usr/bin/env python3
"""
Test profile saving with exact frontend data format
"""

import requests
import json

def test_profile_with_frontend_data():
    """Test profile saving with the exact data format the frontend sends"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Profile Save with Frontend Data Format")
    print("=" * 60)
    
    # Login
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    
    try:
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        if response.status_code != 200:
            print(f"❌ Login failed: {response.status_code}")
            return
        
        token = response.json().get('access_token')
        headers = {'Authorization': f'Bearer {token}'}
        print("✅ Login successful")
        
    except Exception as e:
        print(f"❌ Login error: {e}")
        return
    
    # Test with exact frontend data format (empty strings)
    frontend_data = {
        "gender": "male",
        "date_of_birth": "",  # Empty string like frontend sends
        "weight": "70",
        "height": "175",
        "activity_level": "moderately_active",
        "diet_type": "",  # Empty string
        "sleep_pattern": "",  # Empty string
        "smoking_habit": "",  # Empty string
        "drinking_habit": "",  # Empty string
        "city": "",  # Empty string
        "country": "",  # Empty string
        "latitude": "",  # Empty string
        "longitude": ""  # Empty string
    }
    
    print(f"\n📤 Sending frontend data format:")
    print(json.dumps(frontend_data, indent=2))
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=frontend_data, headers=headers)
        print(f"\n📥 Response:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Profile save successful!")
        else:
            print("❌ Profile save failed!")
            
    except Exception as e:
        print(f"❌ Profile save error: {e}")
    
    # Test with cleaned data (convert empty strings to None)
    cleaned_data = {}
    for key, value in frontend_data.items():
        if value == "":
            cleaned_data[key] = None
        else:
            cleaned_data[key] = value
    
    print(f"\n📤 Sending cleaned data format:")
    print(json.dumps(cleaned_data, indent=2))
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=cleaned_data, headers=headers)
        print(f"\n📥 Response:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Cleaned profile save successful!")
        else:
            print("❌ Cleaned profile save failed!")
            
    except Exception as e:
        print(f"❌ Cleaned profile save error: {e}")

if __name__ == "__main__":
    test_profile_with_frontend_data()


