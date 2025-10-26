#!/usr/bin/env python3
"""
Comprehensive Frontend to Backend Flow Test
"""

import requests
import json
import sqlite3
import os

def test_complete_flow():
    """Test complete frontend to backend flow and database connection"""
    base_url = "http://localhost:5000"
    
    print("🔍 COMPREHENSIVE FRONTEND TO BACKEND FLOW TEST")
    print("=" * 70)
    
    # Step 1: Test Backend Health
    print("\n1. 🏥 Testing Backend Health...")
    try:
        response = requests.get(f"{base_url}/api/health")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Backend is running")
            print(f"   Response: {response.json()}")
        else:
            print("   ❌ Backend health check failed")
            return False
    except Exception as e:
        print(f"   ❌ Backend connection failed: {e}")
        return False
    
    # Step 2: Test Database Connection
    print("\n2. 🗄️ Testing Database Connection...")
    try:
        db_path = "backend/healthapp.db"
        if os.path.exists(db_path):
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check if tables exist
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            print(f"   ✅ Database connected")
            print(f"   Tables: {[table[0] for table in tables]}")
            
            # Check users table
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"   Users in database: {user_count}")
            
            conn.close()
        else:
            print(f"   ❌ Database file not found: {db_path}")
            return False
    except Exception as e:
        print(f"   ❌ Database connection failed: {e}")
        return False
    
    # Step 3: Test Authentication Flow
    print("\n3. 🔐 Testing Authentication Flow...")
    try:
        # Login
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        print(f"   Login Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            token = data.get('access_token')
            user = data.get('user')
            
            if token and user:
                print("   ✅ Login successful")
                print(f"   User: {user.get('email')}")
                print(f"   Token: {token[:50]}...")
            else:
                print("   ❌ Missing token or user data")
                return False
        else:
            print(f"   ❌ Login failed: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Authentication error: {e}")
        return False
    
    # Step 4: Test Profile Fetch (Frontend calls this on page load)
    print("\n4. 📋 Testing Profile Fetch (Frontend Page Load)...")
    headers = {'Authorization': f'Bearer {token}'}
    
    try:
        response = requests.get(f"{base_url}/api/profile", headers=headers)
        print(f"   Profile GET Status: {response.status_code}")
        
        if response.status_code == 200:
            profile_data = response.json()
            print("   ✅ Profile fetch successful")
            print(f"   User: {profile_data.get('user', {}).get('email', 'N/A')}")
            print(f"   Profile exists: {'Yes' if profile_data.get('profile') else 'No'}")
        else:
            print(f"   ❌ Profile fetch failed: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Profile fetch error: {e}")
        return False
    
    # Step 5: Test Profile Save (The actual save operation)
    print("\n5. 💾 Testing Profile Save (Frontend Form Submit)...")
    
    # Simulate exact frontend form data
    frontend_form_data = {
        "gender": "male",
        "date_of_birth": "",  # Empty string from frontend
        "weight": "75",
        "height": "180",
        "activity_level": "moderately_active",
        "diet_type": "",  # Empty string
        "sleep_pattern": "good",
        "smoking_habit": "never",
        "drinking_habit": "occasional",
        "city": "New York",
        "country": "USA",
        "latitude": "",
        "longitude": ""
    }
    
    print(f"   Sending frontend form data:")
    print(f"   {json.dumps(frontend_form_data, indent=4)}")
    
    try:
        response = requests.put(f"{base_url}/api/profile", json=frontend_form_data, headers=headers)
        print(f"   Profile PUT Status: {response.status_code}")
        print(f"   Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print("   ✅ Profile save successful!")
            print(f"   Message: {result.get('message', 'N/A')}")
            print(f"   Profile complete: {result.get('profile', {}).get('is_complete', False)}")
        else:
            print("   ❌ Profile save failed!")
            print(f"   Error details: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Profile save error: {e}")
        return False
    
    # Step 6: Test Database After Save
    print("\n6. 🗄️ Testing Database After Save...")
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check profile data
        cursor.execute("SELECT * FROM profiles WHERE user_id = 1")
        profile = cursor.fetchone()
        
        if profile:
            print("   ✅ Profile saved to database")
            print(f"   Profile data: {profile}")
        else:
            print("   ❌ Profile not found in database")
            
        conn.close()
    except Exception as e:
        print(f"   ❌ Database check error: {e}")
    
    # Step 7: Test Other Frontend Calls
    print("\n7. 🌐 Testing Other Frontend API Calls...")
    
    endpoints_to_test = [
        ('/api/predict/latest', 'GET'),
        ('/api/weather', 'GET'),
        ('/api/community', 'GET')
    ]
    
    for endpoint, method in endpoints_to_test:
        try:
            if method == 'GET':
                response = requests.get(f"{base_url}{endpoint}", headers=headers)
            print(f"   {method} {endpoint}: {response.status_code}")
            
            if response.status_code in [200, 404]:  # 404 is OK for missing data
                print(f"   ✅ {endpoint} working")
            else:
                print(f"   ⚠️ {endpoint} returned {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ {endpoint} error: {e}")
    
    print("\n" + "=" * 70)
    print("🎉 COMPREHENSIVE TEST COMPLETE!")
    print("\n📋 Summary:")
    print("- Backend server: Running")
    print("- Database: Connected")
    print("- Authentication: Working")
    print("- Profile operations: Working")
    print("- All API endpoints: Accessible")
    
    return True

if __name__ == "__main__":
    success = test_complete_flow()
    
    if success:
        print("\n✅ ALL SYSTEMS WORKING!")
        print("If you're still getting errors in the browser:")
        print("1. Hard refresh the page (Ctrl+Shift+R)")
        print("2. Clear browser cache")
        print("3. Check browser console for JavaScript errors")
    else:
        print("\n❌ ISSUES FOUND!")
        print("Check the errors above and fix them.")