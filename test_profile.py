#!/usr/bin/env python3
"""
Test profile functionality
"""

import requests
import json

def test_profile():
    """Test profile endpoints"""
    base_url = "http://localhost:5000"
    
    print("Testing profile functionality...")
    print("=" * 50)
    
    # First, login to get a token
    print("1. Logging in...")
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    
    try:
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        if response.status_code != 200:
            print(f"❌ Login failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
        
        data = response.json()
        token = data.get('access_token')
        if not token:
            print("❌ No token received")
            return False
        
        print(f"✅ Login successful, token: {token[:50]}...")
        
        # Test profile GET
        print("\n2. Testing profile GET...")
        headers = {'Authorization': f'Bearer {token}'}
        response = requests.get(f"{base_url}/api/profile", headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Profile GET working")
            profile_data = response.json()
            print(f"   User: {profile_data.get('user', {}).get('email', 'N/A')}")
            print(f"   Profile: {'Present' if profile_data.get('profile') else 'None'}")
        else:
            print(f"❌ Profile GET failed: {response.text}")
        
        # Test profile PUT
        print("\n3. Testing profile PUT...")
        profile_update = {
            "gender": "male",
            "date_of_birth": "1990-01-01",
            "weight": "70",
            "height": "175",
            "activity_level": "moderately_active",
            "diet_type": "omnivore",
            "sleep_pattern": "good",
            "smoking_habit": "never",
            "drinking_habit": "occasional",
            "city": "Test City",
            "country": "Test Country"
        }
        
        response = requests.put(f"{base_url}/api/profile", json=profile_update, headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Profile PUT working")
            print(f"   Response: {response.json().get('message', 'N/A')}")
        else:
            print(f"❌ Profile PUT failed: {response.text}")
        
        # Test lab results POST
        print("\n4. Testing lab results POST...")
        lab_data = {
            "cholesterol": "200",
            "glucose": "90",
            "systolic_bp": "120",
            "diastolic_bp": "80",
            "heart_rate": "70"
        }
        
        response = requests.post(f"{base_url}/api/profile/labs", json=lab_data, headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 201:
            print("✅ Lab results POST working")
            print(f"   Response: {response.json().get('message', 'N/A')}")
        else:
            print(f"❌ Lab results POST failed: {response.text}")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    test_profile()


