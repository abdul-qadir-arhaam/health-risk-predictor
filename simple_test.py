#!/usr/bin/env python3
"""
Simple backend test without Unicode characters
"""

import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_basic_imports():
    """Test basic imports"""
    try:
        print("Testing basic imports...")
        
        import flask
        print("PASS: Flask imported")
        
        from flask_cors import CORS
        print("PASS: Flask-CORS imported")
        
        from flask_jwt_extended import JWTManager
        print("PASS: Flask-JWT-Extended imported")
        
        from flask_sqlalchemy import SQLAlchemy
        print("PASS: Flask-SQLAlchemy imported")
        
        import pymysql
        print("PASS: PyMySQL imported")
        
        import requests
        print("PASS: Requests imported")
        
        from reportlab.pdfgen import canvas
        print("PASS: ReportLab imported")
        
        from dotenv import load_dotenv
        print("PASS: Python-dotenv imported")
        
        return True
        
    except ImportError as e:
        print(f"FAIL: Import error - {e}")
        return False

def test_app():
    """Test Flask app creation"""
    try:
        print("\nTesting Flask app...")
        
        from app import app
        print("PASS: Flask app created")
        
        print(f"PASS: App debug mode: {app.debug}")
        print(f"PASS: App secret key configured: {bool(app.config.get('SECRET_KEY'))}")
        
        return True
        
    except Exception as e:
        print(f"FAIL: App creation error - {e}")
        return False

def test_models():
    """Test model imports"""
    try:
        print("\nTesting models...")
        
        from models.user import User
        print("PASS: User model")
        
        from models.profile import Profile
        print("PASS: Profile model")
        
        from models.lab_result import LabResult
        print("PASS: LabResult model")
        
        from models.prediction import Prediction
        print("PASS: Prediction model")
        
        from models.recipe import Recipe
        print("PASS: Recipe model")
        
        from models.diet_plan import DietPlan
        print("PASS: DietPlan model")
        
        from models.report import Report
        print("PASS: Report model")
        
        return True
        
    except Exception as e:
        print(f"FAIL: Model import error - {e}")
        return False

def main():
    """Main test function"""
    print("Backend Component Testing")
    print("=" * 40)
    
    success = True
    
    success &= test_basic_imports()
    success &= test_app()
    success &= test_models()
    
    print("\n" + "=" * 40)
    if success:
        print("SUCCESS: All backend components are working!")
        print("\nNext steps:")
        print("1. Set up MySQL database")
        print("2. Configure environment variables")
        print("3. Run: python backend/app.py")
    else:
        print("FAILED: Some backend components have issues.")
        print("Please check the errors above.")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())


