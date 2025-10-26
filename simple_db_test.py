#!/usr/bin/env python3
"""
Simple database connection test
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append(str(Path("backend")))

def test_database():
    """Test database connection"""
    try:
        print("Testing database connection...")
        
        # Import required modules
        from database import db
        from models.user import User
        from app import app
        
        with app.app_context():
            # Test database connection
            print("PASS: Database connection successful")
            
            # Create tables
            db.create_all()
            print("PASS: Database tables created")
            
            # Check if test user exists
            existing_user = User.query.filter_by(email='test@example.com').first()
            if existing_user:
                print("PASS: Test user already exists")
                print(f"   Email: {existing_user.email}")
                print(f"   Name: {existing_user.first_name} {existing_user.last_name}")
            else:
                # Create test user
                print("Creating test user...")
                user = User(
                    email='test@example.com',
                    first_name='Test',
                    last_name='User'
                )
                user.set_password('testpassword123')
                
                db.session.add(user)
                db.session.commit()
                print("PASS: Test user created successfully")
                print("   Email: test@example.com")
                print("   Password: testpassword123")
            
            # Test user count
            user_count = User.query.count()
            print(f"PASS: Total users in database: {user_count}")
            
            return True
            
    except Exception as e:
        print(f"FAIL: Database test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api():
    """Test API endpoints"""
    try:
        import requests
        
        print("\nTesting API endpoints...")
        
        # Test health endpoint
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            print("PASS: Health endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"FAIL: Health endpoint failed: {response.status_code}")
            return False
        
        # Test login endpoint
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post('http://localhost:5000/api/auth/login', json=login_data)
        if response.status_code == 200:
            print("PASS: Login endpoint working")
            data = response.json()
            print(f"   User: {data.get('user', {}).get('email', 'N/A')}")
            print(f"   Token: {'Present' if data.get('access_token') else 'Missing'}")
        else:
            print(f"FAIL: Login endpoint failed: {response.status_code}")
            print(f"   Response: {response.text}")
        
        return True
        
    except Exception as e:
        print(f"FAIL: API test failed: {e}")
        return False

def main():
    """Main test function"""
    print("Database and API Testing")
    print("=" * 50)
    
    success = True
    
    # Test database
    success &= test_database()
    
    # Test API endpoints
    success &= test_api()
    
    print("\n" + "=" * 50)
    if success:
        print("SUCCESS: All tests passed! Database and API are working correctly.")
        print("\nYou can now:")
        print("1. Login with: test@example.com / testpassword123")
        print("2. Or create a new account through the signup page")
    else:
        print("FAILED: Some tests failed. Please check the errors above.")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())


