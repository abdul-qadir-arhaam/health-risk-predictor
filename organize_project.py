#!/usr/bin/env python3
"""
Script to organize the project structure by moving files to proper directories
"""

import os
import shutil
from pathlib import Path

def copy_file(src, dst):
    """Copy file from src to dst, creating directories if needed"""
    dst_path = Path(dst)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"✅ Copied: {src} -> {dst}")

def main():
    # Define the file mappings
    file_mappings = [
        # Backend models
        ("server/models/lab_result.py", "backend/models/lab_result.py"),
        ("server/models/prediction.py", "backend/models/prediction.py"),
        ("server/models/recipe.py", "backend/models/recipe.py"),
        ("server/models/report.py", "backend/models/report.py"),
        ("server/models/diet_plan.py", "backend/models/diet_plan.py"),
        
        # Backend routes
        ("server/routes/auth.py", "backend/routes/auth.py"),
        ("server/routes/profile.py", "backend/routes/profile.py"),
        ("server/routes/predict.py", "backend/routes/predict.py"),
        ("server/routes/weather.py", "backend/routes/weather.py"),
        ("server/routes/community.py", "backend/routes/community.py"),
        ("server/routes/recipe.py", "backend/routes/recipe.py"),
        ("server/routes/diet.py", "backend/routes/diet.py"),
        ("server/routes/reports.py", "backend/routes/reports.py"),
        
        # Backend services
        ("server/services/ai_service.py", "backend/services/ai_service.py"),
        ("server/services/weather_service.py", "backend/services/weather_service.py"),
        ("server/services/pdf_service.py", "backend/services/pdf_service.py"),
    ]
    
    # Copy all files
    for src, dst in file_mappings:
        if os.path.exists(src):
            copy_file(src, dst)
        else:
            print(f"❌ Source file not found: {src}")
    
    print("\n🎉 Project organization complete!")

if __name__ == "__main__":
    main()


