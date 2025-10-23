#!/usr/bin/env python3
"""
Health App Setup Script
Automates the setup process for the AI-powered Health Application
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, cwd=cwd, shell=shell, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {command}")
            return True
        else:
            print(f"❌ {command}")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {command}")
        print(f"Exception: {str(e)}")
        return False

def check_python():
    """Check if Python is installed"""
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Python found: {result.stdout.strip()}")
            return True
    except:
        pass
    
    print("❌ Python not found. Please install Python 3.8+")
    return False

def check_node():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js found: {result.stdout.strip()}")
            return True
    except:
        pass
    
    print("❌ Node.js not found. Please install Node.js 16+")
    return False

def check_mysql():
    """Check if MySQL is available"""
    try:
        result = subprocess.run(["mysql", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ MySQL found: {result.stdout.strip()}")
            return True
    except:
        pass
    
    print("⚠️  MySQL not found in PATH. Please ensure MySQL is installed and running.")
    return False

def setup_backend():
    """Setup backend environment"""
    print("\n🔧 Setting up Backend...")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("❌ Backend directory not found!")
        return False
    
    # Create virtual environment
    venv_path = backend_dir / "venv"
    if not venv_path.exists():
        print("Creating Python virtual environment...")
        if not run_command(f"{sys.executable} -m venv venv", cwd=backend_dir):
            return False
    
    # Determine activation script
    if os.name == 'nt':  # Windows
        activate_script = venv_path / "Scripts" / "activate.bat"
        pip_cmd = venv_path / "Scripts" / "pip"
    else:  # Unix/Linux/macOS
        activate_script = venv_path / "bin" / "activate"
        pip_cmd = venv_path / "bin" / "pip"
    
    # Install requirements
    requirements_file = backend_dir / "requirements.txt"
    if requirements_file.exists():
        print("Installing Python dependencies...")
        if not run_command(f'"{pip_cmd}" install -r requirements.txt', cwd=backend_dir):
            return False
    else:
        print("❌ requirements.txt not found!")
        return False
    
    # Create .env file if it doesn't exist
    env_file = backend_dir / ".env"
    env_example = backend_dir / "env.example"
    
    if not env_file.exists() and env_example.exists():
        print("Creating .env file from template...")
        shutil.copy(env_example, env_file)
        print("⚠️  Please update backend/.env with your actual configuration values")
    
    print("✅ Backend setup completed!")
    return True

def setup_frontend():
    """Setup frontend environment"""
    print("\n🔧 Setting up Frontend...")
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found!")
        return False
    
    # Install npm dependencies
    package_json = frontend_dir / "package.json"
    if package_json.exists():
        print("Installing Node.js dependencies...")
        if not run_command("npm install", cwd=frontend_dir):
            return False
    else:
        print("❌ package.json not found!")
        return False
    
    print("✅ Frontend setup completed!")
    return True

def setup_database():
    """Setup database"""
    print("\n🔧 Setting up Database...")
    
    # Check if database init script exists
    db_init_script = Path("database") / "init_db.py"
    if db_init_script.exists():
        print("Initializing database...")
        if not run_command(f"{sys.executable} init_db.py", cwd="database"):
            print("⚠️  Database initialization failed. Please check your MySQL connection.")
            return False
    else:
        print("⚠️  Database initialization script not found!")
        return False
    
    print("✅ Database setup completed!")
    return True

def create_startup_scripts():
    """Create startup scripts for easy development"""
    print("\n📝 Creating startup scripts...")
    
    # Backend startup script
    if os.name == 'nt':  # Windows
        backend_script = """@echo off
echo Starting Health App Backend...
cd backend
call venv\\Scripts\\activate
python app.py
pause
"""
        with open("start_backend.bat", "w") as f:
            f.write(backend_script)
        
        # Frontend startup script
        frontend_script = """@echo off
echo Starting Health App Frontend...
cd frontend
npm start
pause
"""
        with open("start_frontend.bat", "w") as f:
            f.write(frontend_script)
    else:  # Unix/Linux/macOS
        backend_script = """#!/bin/bash
echo "Starting Health App Backend..."
cd backend
source venv/bin/activate
python app.py
"""
        with open("start_backend.sh", "w") as f:
            f.write(backend_script)
        os.chmod("start_backend.sh", 0o755)
        
        # Frontend startup script
        frontend_script = """#!/bin/bash
echo "Starting Health App Frontend..."
cd frontend
npm start
"""
        with open("start_frontend.sh", "w") as f:
            f.write(frontend_script)
        os.chmod("start_frontend.sh", 0o755)
    
    print("✅ Startup scripts created!")
    return True

def main():
    """Main setup function"""
    print("🚀 Health App Setup")
    print("=" * 50)
    
    # Check prerequisites
    print("🔍 Checking prerequisites...")
    python_ok = check_python()
    node_ok = check_node()
    mysql_ok = check_mysql()
    
    if not python_ok or not node_ok:
        print("\n❌ Prerequisites not met. Please install the required software.")
        return 1
    
    if not mysql_ok:
        print("\n⚠️  MySQL not found. Database setup may fail.")
    
    # Setup components
    success = True
    
    success &= setup_backend()
    success &= setup_frontend()
    success &= setup_database()
    success &= create_startup_scripts()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 Setup completed successfully!")
        print("\n📋 Next Steps:")
        print("1. Update backend/.env with your configuration")
        print("2. Start the backend server:")
        if os.name == 'nt':
            print("   - Run start_backend.bat")
        else:
            print("   - Run ./start_backend.sh")
        print("3. Start the frontend server:")
        if os.name == 'nt':
            print("   - Run start_frontend.bat")
        else:
            print("   - Run ./start_frontend.sh")
        print("4. Open http://localhost:3000 in your browser")
        print("\n🧪 To test the application, run: python test_app.py")
    else:
        print("❌ Setup failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())


