#!/usr/bin/env python3
"""
Setup script for Weather Dashboard Python application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required Python packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        return False
    return True

def check_env_file():
    """Check if .env file exists and has API key"""
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Please create a .env file with your OpenWeatherMap API key")
        return False
    
    with open('.env', 'r') as f:
        content = f.read()
        if 'OPENWEATHER_API_KEY=' not in content:
            print("❌ API key not found in .env file")
            return False
    
    print("✅ .env file found with API key")
    return True

def run_app():
    """Run the Streamlit application"""
    print("Starting Weather Dashboard...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Thanks for using Weather Dashboard!")
    except Exception as e:
        print(f"❌ Error running app: {e}")

def main():
    print("🌤️ Weather Dashboard Setup")
    print("=" * 30)
    
    if not install_requirements():
        return
    
    if not check_env_file():
        print("\n📝 To get an API key:")
        print("1. Visit https://openweathermap.org/api")
        print("2. Sign up for a free account")
        print("3. Generate an API key")
        print("4. Add it to your .env file: OPENWEATHER_API_KEY=your_key_here")
        return
    
    print("\n🚀 Setup complete! Starting application...")
    run_app()

if __name__ == "__main__":
    main()