#!/usr/bin/env python3
"""
Script to view data stored in the Health App database
"""

import sqlite3
import json
from datetime import datetime

def view_database_data():
    """View all data in the health app database"""
    
    try:
        # Connect to SQLite database
        conn = sqlite3.connect('instance/healthapp.db')
        cursor = conn.cursor()
        
        print("🏥 Health App Database Viewer")
        print("=" * 50)
        
        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print(f"\n📋 Found {len(tables)} tables:")
        for table in tables:
            print(f"  - {table[0]}")
        
        print("\n" + "=" * 50)
        
        # View data from each table
        for table_name in [table[0] for table in tables]:
            print(f"\n🔍 Table: {table_name}")
            print("-" * 30)
            
            try:
                # Get table structure
                cursor.execute(f"PRAGMA table_info({table_name})")
                columns = cursor.fetchall()
                
                # Get data count
                cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cursor.fetchone()[0]
                
                print(f"Columns: {len(columns)} | Records: {count}")
                
                if count > 0:
                    # Get sample data (first 3 records)
                    cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
                    rows = cursor.fetchall()
                    
                    # Get column names
                    column_names = [column[1] for column in columns]
                    
                    print(f"\nSample data:")
                    for i, row in enumerate(rows, 1):
                        print(f"\nRecord {i}:")
                        for j, value in enumerate(row):
                            col_name = column_names[j]
                            # Format JSON fields nicely
                            if isinstance(value, str) and (value.startswith('[') or value.startswith('{')):
                                try:
                                    parsed = json.loads(value)
                                    print(f"  {col_name}: {json.dumps(parsed, indent=4)}")
                                except:
                                    print(f"  {col_name}: {value}")
                            else:
                                print(f"  {col_name}: {value}")
                else:
                    print("No data found in this table.")
                    
            except Exception as e:
                print(f"Error reading table {table_name}: {e}")
        
        conn.close()
        print(f"\n✅ Database viewing completed!")
        
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")

if __name__ == "__main__":
    view_database_data()

