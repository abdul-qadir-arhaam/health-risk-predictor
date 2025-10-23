#!/usr/bin/env python3
"""
Cleanup script to remove old project structure
"""

import os
import shutil
from pathlib import Path

def cleanup_old_structure():
    """Remove old server directory and organize project"""
    print("Cleaning up project structure...")
    
    # Remove old server directory if it exists
    server_dir = Path("server")
    if server_dir.exists():
        print("Removing old server directory...")
        shutil.rmtree(server_dir)
        print("✅ Old server directory removed")
    else:
        print("✅ No old server directory found")
    
    # Remove temporary files
    temp_files = [
        "organize_project.py",
        "test_backend.py",
        "simple_test.py",
        "cleanup.py"
    ]
    
    for file in temp_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"✅ Removed {file}")
    
    print("\n🎉 Project cleanup completed!")
    print("The project is now properly organized with:")
    print("- backend/ directory for Flask API")
    print("- client/ directory for React frontend")
    print("- database/ directory for database files")
    print("- Clean documentation and setup scripts")

if __name__ == "__main__":
    cleanup_old_structure()


