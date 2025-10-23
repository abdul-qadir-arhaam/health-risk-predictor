#!/usr/bin/env python3
"""
Database initialization script for Health App
"""

import os
import sys
import pymysql
from dotenv import load_dotenv

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

def init_database():
    """Initialize the database with schema and sample data"""
    
    # Load environment variables
    load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'backend', '.env'))
    
    # Database connection parameters
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASS', ''),
        'charset': 'utf8mb4'
    }
    
    db_name = os.getenv('DB_NAME', 'healthapp')
    
    try:
        # Connect to MySQL server
        print("Connecting to MySQL server...")
        connection = pymysql.connect(**db_config)
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        print(f"Creating database '{db_name}' if it doesn't exist...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        cursor.execute(f"USE {db_name}")
        
        # Read and execute schema
        schema_file = os.path.join(os.path.dirname(__file__), 'schema.sql')
        if os.path.exists(schema_file):
            print("Executing database schema...")
            with open(schema_file, 'r', encoding='utf-8') as f:
                schema_sql = f.read()
            
            # Split by semicolon and execute each statement
            statements = [stmt.strip() for stmt in schema_sql.split(';') if stmt.strip()]
            for statement in statements:
                if statement:
                    cursor.execute(statement)
            
            connection.commit()
            print("✅ Database schema created successfully!")
        else:
            print("❌ Schema file not found!")
            return False
        
        # Test database connection
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"✅ Database initialized with {len(tables)} tables:")
        for table in tables:
            print(f"  - {table[0]}")
        
        cursor.close()
        connection.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return False

def test_connection():
    """Test database connection"""
    try:
        from app import db, app
        
        with app.app_context():
            # Test connection
            db.engine.execute('SELECT 1')
            print("✅ Database connection test successful!")
            return True
            
    except Exception as e:
        print(f"❌ Database connection test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Health App Database Initialization")
    print("=" * 50)
    
    # Initialize database
    if init_database():
        print("\n🧪 Testing database connection...")
        if test_connection():
            print("\n🎉 Database setup completed successfully!")
        else:
            print("\n⚠️  Database setup completed but connection test failed.")
    else:
        print("\n❌ Database setup failed!")
        sys.exit(1)


