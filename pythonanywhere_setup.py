#!/usr/bin/env python3
"""
Setup script for PythonAnywhere deployment
This script can be used to automate some deployment steps
"""

import os
import sys
import subprocess
import json

def check_python_version():
    """Check if we're running on PythonAnywhere with a compatible Python version"""
    print("Checking Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    # PythonAnywhere typically supports Python 3.6+
    if version.major >= 3 and version.minor >= 6:
        print("✓ Python version is compatible")
        return True
    else:
        print("✗ Python version may not be compatible with edge-tts")
        return False

def install_requirements():
    """Install required packages"""
    print("Installing requirements...")
    try:
        # Try PythonAnywhere-specific requirements first
        if os.path.exists("requirements_pythonanywhere.txt"):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_pythonanywhere.txt"])
            print("✓ Requirements installed successfully from requirements_pythonanywhere.txt")
        else:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✓ Requirements installed successfully from requirements.txt")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install requirements: {e}")
        return False

def test_imports():
    """Test if we can import required modules"""
    print("Testing imports...")
    try:
        import flask
        print("✓ Flask imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Flask: {e}")
        return False
        
    try:
        import edge_tts
        print("✓ edge-tts imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import edge-tts: {e}")
        return False
        
    try:
        import flask_bootstrap
        # Test the correct Bootstrap class for PythonAnywhere
        from flask_bootstrap import Bootstrap
        print("✓ Flask-Bootstrap imported successfully")
        print("✓ Bootstrap class available (compatible with PythonAnywhere)")
    except ImportError as e:
        print(f"✗ Failed to import Flask-Bootstrap: {e}")
        return False
    except AttributeError as e:
        print(f"✗ Flask-Bootstrap version incompatible: {e}")
        print("  PythonAnywhere requires 'Bootstrap' not 'Bootstrap5'")
        return False
        
    return True

def test_voice_files():
    """Check if voice JSON files exist"""
    print("Checking voice files...")
    voice_files = [
        'all_voices.json',
        'organized_voices.json',
        'location_organized_voices.json'
    ]
    
    for file in voice_files:
        if os.path.exists(file):
            print(f"✓ {file} found")
        else:
            print(f"⚠ {file} not found (will use fallback voices)")

def create_wsgi_file(username, project_folder):
    """Create or update the WSGI configuration file"""
    wsgi_content = f'''# WSGI configuration file for PythonAnywhere deployment
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/{username}/{project_folder}'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import your Flask application
from tts_webapp import app as application

# This is important for Flask apps
application.secret_key = "{os.urandom(24).hex()}"

if __name__ == "__main__":
    application.run()
'''
    
    with open('tts_webapp_wsgi.py', 'w') as f:
        f.write(wsgi_content)
    
    print("✓ WSGI configuration file created/updated")

def main():
    """Main setup function"""
    print("PythonAnywhere Deployment Setup Script")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install requirements
    if not install_requirements():
        return False
    
    # Test imports
    if not test_imports():
        return False
    
    # Check voice files
    test_voice_files()
    
    print("\n" + "=" * 40)
    print("Setup completed successfully!")
    print("\nNext steps:")
    print("1. Upload all files to PythonAnywhere")
    print("2. Create a virtual environment")
    print("3. Configure the web app with the WSGI file")
    print("4. Reload the web application")
    
    return True

if __name__ == "__main__":
    main()