#!/usr/bin/env python3
"""
Debug profile saving issue
"""

import requests
import json

def debug_profile_issue():
    """Debug why profile saving fails"""
    base_url = "http://localhost:5000"
    
    print("🔍 Debugging Profile Saving Issue")
    print("=" * 50)
    
    # Step 1: Test health endpoint
    print("\n1. Testing backend health...")
    try:
        response = requests.get(f"{base_url}/api/health")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Backend is running")
        else:
            print("   ❌ Backend not working")
            return
    except Exception as e:
        print(f"   ❌ Backend connection failed: {e}")
        return
    
    # Step 2: Login to get token
    print("\n2. Testing login...")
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
            if token:
                print("   ✅ Login successful, got token")
                print(f"   Token: {token[:50]}...")
            else:
                print("   ❌ No token received")
                return
        else:
            print(f"   ❌ Login failed: {response.text}")
            return
    except Exception as e:
        print(f"   ❌ Login error: {e}")
        return
    
    # Step 3: Test profile GET
    print("\n3. Testing profile GET...")
    headers = {'Authorization': f'Bearer {token}'}
    try:
        response = requests.get(f"{base_url}/api/profile", headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Profile GET working")
            profile_data = response.json()
            print(f"   User: {profile_data.get('user', {}).get('email', 'N/A')}")
            print(f"   Profile exists: {'Yes' if profile_data.get('profile') else 'No'}")
        else:
            print(f"   ❌ Profile GET failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Profile GET error: {e}")
    
    # Step 4: Test profile PUT (the actual save operation)
    print("\n4. Testing profile saving (PUT)...")
    profile_data = {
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
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=profile_data, headers=headers)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text}")
        
        if response.status_code == 200:
            print("   ✅ Profile saving working!")
            result = response.json()
            print(f"   Message: {result.get('message', 'N/A')}")
            print(f"   Profile complete: {result.get('profile', {}).get('is_complete', False)}")
        else:
            print(f"   ❌ Profile saving failed!")
            print(f"   Error details: {response.text}")
            
            # Check specific error types
            if response.status_code == 401:
                print("   🔍 Issue: Authentication failed - token might be invalid")
            elif response.status_code == 400:
                print("   🔍 Issue: Bad request - check data format")
            elif response.status_code == 500:
                print("   🔍 Issue: Server error - check backend logs")
            elif response.status_code == 404:
                print("   🔍 Issue: Route not found - check if profile route is registered")
                
    except Exception as e:
        print(f"   ❌ Profile saving error: {e}")
    
    # Step 5: Test with minimal data
    print("\n5. Testing with minimal required data...")
    minimal_data = {
        "gender": "male",
        "date_of_birth": "1990-01-01",
        "weight": "70",
        "height": "175",
        "activity_level": "moderately_active"
    }
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=minimal_data, headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Minimal profile saving working!")
        else:
            print(f"   ❌ Minimal profile saving failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Minimal profile saving error: {e}")
    
    print("\n" + "=" * 50)
    print("🔍 Debug Summary:")
    print("- Check if backend server is running on port 5000")
    print("- Check if profile routes are registered")
    print("- Check if database is accessible")
    print("- Check if JWT authentication is working")

if __name__ == "__main__":
    debug_profile_issue()


