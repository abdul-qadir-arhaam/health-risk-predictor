#!/usr/bin/env python3
"""
Test server routes directly
"""

import requests
import json

def test_all_endpoints():
    """Test all available endpoints"""
    base_url = "http://localhost:5000"
    
    print("Testing all endpoints...")
    print("=" * 50)
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/api/health")
        print(f"Health: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health: ERROR - {e}")
    
    # Test auth endpoints
    auth_endpoints = [
        ("/api/auth/signup", "POST"),
        ("/api/auth/login", "POST"),
        ("/api/auth/me", "GET"),
        ("/api/auth/logout", "POST")
    ]
    
    for endpoint, method in auth_endpoints:
        try:
            if method == "POST":
                response = requests.post(f"{base_url}{endpoint}", json={})
            else:
                response = requests.get(f"{base_url}{endpoint}")
            
            print(f"{endpoint} ({method}): {response.status_code}")
            if response.status_code != 200:
                print(f"  Response: {response.text[:100]}")
        except Exception as e:
            print(f"{endpoint} ({method}): ERROR - {e}")
    
    # Test other endpoints
    other_endpoints = [
        "/api/profile",
        "/api/predict",
        "/api/weather",
        "/api/community",
        "/api/recipe",
        "/api/diet",
        "/api/reports"
    ]
    
    print("\nOther endpoints:")
    for endpoint in other_endpoints:
        try:
            response = requests.get(f"{base_url}{endpoint}")
            print(f"{endpoint}: {response.status_code}")
        except Exception as e:
            print(f"{endpoint}: ERROR - {e}")

if __name__ == "__main__":
    test_all_endpoints()


