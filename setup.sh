#!/bin/bash
# Setup script for PythonAnywhere deployment

echo "Setting up Edge TTS Web App on PythonAnywhere..."

# Check if we're on PythonAnywhere
if [[ ! -d "/home" ]] || [[ ! -d "/var/www" ]]; then
    echo "Warning: This script is designed for PythonAnywhere"
    echo "You don't appear to be on a PythonAnywhere system"
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Create virtual environment
echo "Creating virtual environment..."
mkvirtualenv tts-engine --python=/usr/bin/python3.9

# Activate virtual environment
echo "Activating virtual environment..."
workon tts-engine

# Install requirements
echo "Installing requirements..."
# Use PythonAnywhere-specific requirements file if it exists
if [ -f "requirements_pythonanywhere.txt" ]; then
    pip install -r requirements_pythonanywhere.txt
else
    pip install -r requirements.txt
fi

# Check if installation was successful
if pip show edge-tts > /dev/null 2>&1; then
    echo "✓ edge-tts installed successfully"
else
    echo "✗ Failed to install edge-tts"
    exit 1
fi

# Create/Update WSGI file
echo "Creating WSGI configuration file..."
cat > tts_webapp_wsgi.py << 'EOF'
# WSGI configuration file for PythonAnywhere deployment
import sys
import os

# Add your project directory to the sys.path
project_home = os.path.dirname(os.path.abspath(__file__))
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import your Flask application
from tts_webapp import app as application

if __name__ == "__main__":
    application.run()
EOF

echo "✓ WSGI configuration file created"

echo ""
echo "Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Go to the 'Web' tab in PythonAnywhere"
echo "2. Add a new web application with Manual configuration"
echo "3. Set the source code path to your project directory"
echo "4. Set the WSGI configuration file to tts_webapp_wsgi.py"
echo "5. Set the virtual environment path to /home/$(whoami)/.virtualenvs/tts-engine"
echo "6. Reload the web application"
echo "7. Visit your app at https://$(whoami).pythonanywhere.com"