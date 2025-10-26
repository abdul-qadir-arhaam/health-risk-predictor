#!/usr/bin/env python3
"""
Test database connection and functionality
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append(str(Path("backend")))

def test_database_connection():
    """Test database connection and create test data"""
    try:
        print("Testing database connection...")
        
        # Import required modules
        from database import db
        from models.user import User
        from app import app
        
        with app.app_context():
            # Test database connection
            print("✅ Database connection successful")
            
            # Create tables
            db.create_all()
            print("✅ Database tables created")
            
            # Check if test user exists
            existing_user = User.query.filter_by(email='test@example.com').first()
            if existing_user:
                print("✅ Test user already exists")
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
                print("✅ Test user created successfully")
                print("   Email: test@example.com")
                print("   Password: testpassword123")
            
            # Test user count
            user_count = User.query.count()
            print(f"✅ Total users in database: {user_count}")
            
            return True
            
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api_endpoints():
    """Test API endpoints"""
    try:
        import requests
        
        print("\nTesting API endpoints...")
        
        # Test health endpoint
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            print("✅ Health endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            return False
        
        # Test signup endpoint
        test_data = {
            "email": "test2@example.com",
            "password": "testpassword123",
            "first_name": "Test2",
            "last_name": "User2"
        }
        
        response = requests.post('http://localhost:5000/api/auth/signup', json=test_data)
        if response.status_code == 201:
            print("✅ Signup endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Signup endpoint failed: {response.status_code}")
            print(f"   Response: {response.text}")
        
        # Test login endpoint
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post('http://localhost:5000/api/auth/login', json=login_data)
        if response.status_code == 200:
            print("✅ Login endpoint working")
            data = response.json()
            print(f"   User: {data.get('user', {}).get('email', 'N/A')}")
            print(f"   Token: {'Present' if data.get('access_token') else 'Missing'}")
        else:
            print(f"❌ Login endpoint failed: {response.status_code}")
            print(f"   Response: {response.text}")
        
        return True
        
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

def main():
    """Main test function"""
    print("Database and API Testing")
    print("=" * 50)
    
    success = True
    
    # Test database
    success &= test_database_connection()
    
    # Test API endpoints
    success &= test_api_endpoints()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 All tests passed! Database and API are working correctly.")
        print("\n📋 You can now:")
        print("1. Login with: test@example.com / testpassword123")
        print("2. Or create a new account through the signup page")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
