# WSGI configuration file for PythonAnywhere deployment
# This file is required for running Flask applications on PythonAnywhere

import sys
import os

# Add your project directory to the sys.path
project_home = os.path.dirname(os.path.abspath(__file__))
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables if needed
# os.environ['FLASK_ENV'] = 'production'

# Import your Flask application
from tts_webapp import app as application

# For debugging purposes, you can print the Python path
# print("Python path:", sys.path)
# print("Project home:", project_home)

if __name__ == "__main__":
    application.run()