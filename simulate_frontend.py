#!/usr/bin/env python3
"""
Comprehensive frontend simulation test
"""

import requests
import json

def simulate_frontend_flow():
    """Simulate the exact frontend flow"""
    base_url = "http://localhost:5000"
    
    print("🔄 Simulating Complete Frontend Flow")
    print("=" * 60)
    
    # Step 1: Login (like frontend does)
    print("\n1. 🔐 Frontend Login Simulation...")
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    
    try:
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            token = data.get('access_token')
            user = data.get('user')
            
            if token and user:
                print("   ✅ Login successful")
                print(f"   User: {user.get('email')}")
                print(f"   Token: {token[:50]}...")
                print(f"   Token stored in localStorage")
            else:
                print("   ❌ Missing token or user data")
                return False
        else:
            print(f"   ❌ Login failed: {response.text}")
            return False
    except Exception as e:
        print(f"   ❌ Login error: {e}")
        return False
    
    # Step 2: Fetch Profile (like frontend does on page load)
    print("\n2. 📋 Frontend Profile Fetch Simulation...")
    headers = {'Authorization': f'Bearer {token}'}
    
    try:
        response = requests.get(f"{base_url}/api/profile", headers=headers)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            profile_data = response.json()
            print("   ✅ Profile fetch successful")
            print(f"   User: {profile_data.get('user', {}).get('email', 'N/A')}")
            print(f"   Profile exists: {'Yes' if profile_data.get('profile') else 'No'}")
            
            # Simulate form data population
            existing_profile = profile_data.get('profile', {})
            form_data = {
                "gender": existing_profile.get('gender', 'male'),
                "date_of_birth": existing_profile.get('date_of_birth', '1990-01-01'),
                "weight": existing_profile.get('weight', '70'),
                "height": existing_profile.get('height', '175'),
                "activity_level": existing_profile.get('activity_level', 'moderately_active'),
                "diet_type": existing_profile.get('diet_type', 'omnivore'),
                "sleep_pattern": existing_profile.get('sleep_pattern', 'good'),
                "smoking_habit": existing_profile.get('smoking_habit', 'never'),
                "drinking_habit": existing_profile.get('drinking_habit', 'occasional'),
                "city": existing_profile.get('city', 'Test City'),
                "country": existing_profile.get('country', 'Test Country')
            }
            print("   📝 Form data populated from existing profile")
            
        else:
            print(f"   ❌ Profile fetch failed: {response.text}")
            # Use default form data
            form_data = {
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
            print("   📝 Using default form data")
            
    except Exception as e:
        print(f"   ❌ Profile fetch error: {e}")
        return False
    
    # Step 3: Profile Update (the actual save operation)
    print("\n3. 💾 Frontend Profile Save Simulation...")
    print(f"   Sending data: {json.dumps(form_data, indent=2)}")
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=form_data, headers=headers)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print("   ✅ Profile save successful!")
            print(f"   Message: {result.get('message', 'N/A')}")
            print(f"   Profile complete: {result.get('profile', {}).get('is_complete', False)}")
            return True
        else:
            print("   ❌ Profile save failed!")
            
            # Detailed error analysis
            if response.status_code == 401:
                print("   🔍 Authentication Error: Token might be invalid or expired")
            elif response.status_code == 400:
                print("   🔍 Bad Request: Check data format or validation")
            elif response.status_code == 422:
                print("   🔍 Validation Error: JWT or data validation failed")
            elif response.status_code == 500:
                print("   🔍 Server Error: Backend internal error")
            elif response.status_code == 404:
                print("   🔍 Not Found: Profile route not registered")
            
            return False
            
    except Exception as e:
        print(f"   ❌ Profile save error: {e}")
        return False
    
    # Step 4: Test Lab Results (bonus test)
    print("\n4. 🧪 Frontend Lab Results Simulation...")
    lab_data = {
        "cholesterol": "200",
        "glucose": "90",
        "systolic_bp": "120",
        "diastolic_bp": "80",
        "heart_rate": "70"
    }
    
    try:
        response = requests.post(f"{base_url}/api/profile/labs", json=lab_data, headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 201:
            print("   ✅ Lab results save successful!")
        else:
            print(f"   ❌ Lab results save failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Lab results save error: {e}")

if __name__ == "__main__":
    success = simulate_frontend_flow()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 Frontend simulation SUCCESSFUL!")
        print("The backend is working correctly.")
        print("If you're still getting 'failed to update profile' in the browser:")
        print("1. Check browser console (F12) for JavaScript errors")
        print("2. Check Network tab for failed requests")
        print("3. Try refreshing the page and logging in again")
        print("4. Clear browser cache and localStorage")
    else:
        print("❌ Frontend simulation FAILED!")
        print("There's an issue with the backend that needs to be fixed.")


