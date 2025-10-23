#!/usr/bin/env python3
"""
Database setup script for Health App
"""

import os
import sys
import pymysql
from pathlib import Path

def create_env_file():
    """Create .env file with database configuration"""
    backend_dir = Path("backend")
    env_file = backend_dir / ".env"
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("Creating .env file...")
    
    # Get database configuration from user
    print("\n📋 Database Configuration")
    print("=" * 40)
    
    db_type = input("Choose database type (1: SQLite for testing, 2: MySQL for production): ").strip()
    
    if db_type == "1":
        db_type = "sqlite"
        db_host = "localhost"
        db_user = "root"
        db_pass = ""
        db_name = "healthapp"
    else:
        db_type = "mysql"
        db_host = input("MySQL Host (default: localhost): ").strip() or "localhost"
        db_user = input("MySQL Username (default: root): ").strip() or "root"
        db_pass = input("MySQL Password: ").strip()
        db_name = input("Database Name (default: healthapp): ").strip() or "healthapp"
    
    # Create .env content
    env_content = f"""SECRET_KEY=health_app_secret_key_2024_very_secure
JWT_SECRET_KEY=jwt_secret_key_health_app_2024_secure
DB_HOST={db_host}
DB_USER={db_user}
DB_PASS={db_pass}
DB_NAME={db_name}
DB_TYPE={db_type}
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here
AI_API_URL=https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium
AI_API_KEY=your_ai_api_key_here
CLIENT_URL=http://localhost:3000
"""
    
    # Write .env file
    try:
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✅ .env file created at {env_file}")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def test_mysql_connection():
    """Test MySQL connection"""
    try:
        # Read .env file
        backend_dir = Path("backend")
        env_file = backend_dir / ".env"
        
        if not env_file.exists():
            print("❌ .env file not found")
            return False
        
        # Parse .env file
        env_vars = {}
        with open(env_file, 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    key, value = line.strip().split('=', 1)
                    env_vars[key] = value
        
        if env_vars.get('DB_TYPE') != 'mysql':
            print("✅ Using SQLite - no connection test needed")
            return True
        
        # Test MySQL connection
        print("Testing MySQL connection...")
        connection = pymysql.connect(
            host=env_vars.get('DB_HOST', 'localhost'),
            user=env_vars.get('DB_USER', 'root'),
            password=env_vars.get('DB_PASS', ''),
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {env_vars.get('DB_NAME', 'healthapp')}")
        connection.commit()
        cursor.close()
        connection.close()
        
        print("✅ MySQL connection successful")
        return True
        
    except Exception as e:
        print(f"❌ MySQL connection failed: {e}")
        print("💡 Make sure MySQL is running and credentials are correct")
        return False

def initialize_database():
    """Initialize database with schema"""
    try:
        print("Initializing database...")
        
        # Add backend to path
        sys.path.append(str(Path("backend")))
        
        # Import and run database initialization
        from database import db
        from app import app
        
        with app.app_context():
            db.create_all()
            print("✅ Database tables created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def create_test_user():
    """Create a test user for login"""
    try:
        print("Creating test user...")
        
        # Add backend to path
        sys.path.append(str(Path("backend")))
        
        from database import db
        from models.user import User
        from app import app
        
        with app.app_context():
            # Check if test user already exists
            existing_user = User.query.filter_by(email='test@example.com').first()
            if existing_user:
                print("✅ Test user already exists")
                return True
            
            # Create test user
            user = User(
                email='test@example.com',
                first_name='Test',
                last_name='User'
            )
            user.set_password('testpassword123')
            
            db.session.add(user)
            db.session.commit()
            
            print("✅ Test user created successfully")
            print("📧 Email: test@example.com")
            print("🔑 Password: testpassword123")
            return True
        
    except Exception as e:
        print(f"❌ Error creating test user: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Health App Database Setup")
    print("=" * 50)
    
    success = True
    
    # Step 1: Create .env file
    success &= create_env_file()
    
    # Step 2: Test database connection
    success &= test_mysql_connection()
    
    # Step 3: Initialize database
    success &= initialize_database()
    
    # Step 4: Create test user
    success &= create_test_user()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 Database setup completed successfully!")
        print("\n📋 Next Steps:")
        print("1. Start the backend server: cd backend && python app.py")
        print("2. Start the frontend server: cd client && npm start")
        print("3. Open http://localhost:3000 in your browser")
        print("4. Login with: test@example.com / testpassword123")
    else:
        print("❌ Database setup failed. Please check the errors above.")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())


