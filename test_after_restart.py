#!/usr/bin/env python3
"""
Test endpoints after server restart
"""

import requests
import json

def test_signup():
    """Test signup endpoint"""
    try:
        data = {
            "email": "newuser@example.com",
            "password": "password123",
            "first_name": "New",
            "last_name": "User"
        }
        
        response = requests.post('http://localhost:5000/api/auth/signup', json=data)
        print(f"Signup Status: {response.status_code}")
        print(f"Signup Response: {response.text}")
        
        if response.status_code == 201:
            print("✅ Signup working!")
            return True
        else:
            print("❌ Signup failed")
            return False
            
    except Exception as e:
        print(f"❌ Signup error: {e}")
        return False

def test_login():
    """Test login endpoint"""
    try:
        data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post('http://localhost:5000/api/auth/login', json=data)
        print(f"Login Status: {response.status_code}")
        print(f"Login Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Login working!")
            return True
        else:
            print("❌ Login failed")
            return False
            
    except Exception as e:
        print(f"❌ Login error: {e}")
        return False

if __name__ == "__main__":
    print("Testing after server restart...")
    print("=" * 50)
    
    # Test signup
    print("Testing signup...")
    signup_works = test_signup()
    
    print("\nTesting login...")
    login_works = test_login()
    
    print("\n" + "=" * 50)
    if signup_works and login_works:
        print("🎉 All endpoints working! You can now use the app.")
    else:
        print("❌ Some endpoints still not working. Please restart the server.")


