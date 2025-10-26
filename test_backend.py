#!/usr/bin/env python3
"""
Simple backend test script
"""

import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("Testing imports...")
        
        # Test Flask
        import flask
        print("Flask imported successfully")
        
        # Test Flask extensions
        from flask_cors import CORS
        print("✅ Flask-CORS imported successfully")
        
        from flask_jwt_extended import JWTManager
        print("✅ Flask-JWT-Extended imported successfully")
        
        from flask_sqlalchemy import SQLAlchemy
        print("✅ Flask-SQLAlchemy imported successfully")
        
        # Test other dependencies
        import pymysql
        print("✅ PyMySQL imported successfully")
        
        import requests
        print("✅ Requests imported successfully")
        
        from reportlab.pdfgen import canvas
        print("✅ ReportLab imported successfully")
        
        from dotenv import load_dotenv
        print("✅ Python-dotenv imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_app_creation():
    """Test if the Flask app can be created"""
    try:
        print("\nTesting Flask app creation...")
        
        from app import app
        print("✅ Flask app created successfully")
        
        # Test app configuration
        print(f"✅ App debug mode: {app.debug}")
        print(f"✅ App secret key configured: {bool(app.config.get('SECRET_KEY'))}")
        
        return True
        
    except Exception as e:
        print(f"❌ App creation error: {e}")
        return False

def test_models():
    """Test if models can be imported"""
    try:
        print("\nTesting model imports...")
        
        from models.user import User
        print("✅ User model imported successfully")
        
        from models.profile import Profile
        print("✅ Profile model imported successfully")
        
        from models.lab_result import LabResult
        print("✅ LabResult model imported successfully")
        
        from models.prediction import Prediction
        print("✅ Prediction model imported successfully")
        
        from models.recipe import Recipe
        print("✅ Recipe model imported successfully")
        
        from models.diet_plan import DietPlan
        print("✅ DietPlan model imported successfully")
        
        from models.report import Report
        print("✅ Report model imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Model import error: {e}")
        return False

def test_routes():
    """Test if routes can be imported"""
    try:
        print("\nTesting route imports...")
        
        from routes.auth import auth_bp
        print("✅ Auth routes imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Route import error: {e}")
        return False

def main():
    """Main test function"""
    print("Backend Component Testing")
    print("=" * 40)
    
    success = True
    
    success &= test_imports()
    success &= test_app_creation()
    success &= test_models()
    success &= test_routes()
    
    print("\n" + "=" * 40)
    if success:
        print("🎉 All backend components are working correctly!")
        print("\n📋 Next steps:")
        print("1. Set up MySQL database")
        print("2. Configure environment variables")
        print("3. Run: python backend/app.py")
    else:
        print("❌ Some backend components have issues.")
        print("Please check the errors above and install missing dependencies.")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
