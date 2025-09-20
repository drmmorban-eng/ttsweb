"""
Configuration file for PythonAnywhere deployment
This file contains settings and configurations specific to PythonAnywhere deployment
"""

import os

# PythonAnywhere specific configurations
class PythonAnywhereConfig:
    # Web app configuration
    PYTHON_VERSION = "python3.9"  # Common Python version on PythonAnywhere
    
    # Virtual environment name
    VENV_NAME = "tts-engine"
    
    # WSGI file path (relative to project root)
    WSGI_FILE = "tts_webapp_wsgi.py"
    
    # Static files configuration (if needed)
    STATIC_FILES = {
        "/static/": "/home/{username}/{project_folder}/static/"
    }
    
    # Common paths on PythonAnywhere
    @staticmethod
    def get_project_path(username, project_folder):
        """Get the full project path on PythonAnywhere"""
        return f"/home/{username}/{project_folder}"
    
    @staticmethod
    def get_venv_path(username, venv_name):
        """Get the virtual environment path on PythonAnywhere"""
        return f"/home/{username}/.virtualenvs/{venv_name}"
    
    # Requirements check
    REQUIRED_PACKAGES = [
        "edge-tts",
        "flask",
        "bootstrap-flask"
    ]
    
    # File structure verification
    REQUIRED_FILES = [
        "tts_webapp.py",
        "requirements.txt",
        "templates/index.html",
        "tts_webapp_wsgi.py"
    ]
    
    OPTIONAL_FILES = [
        "all_voices.json",
        "organized_voices.json",
        "location_organized_voices.json"
    ]

# Environment variables for production
PRODUCTION_ENV_VARS = {
    "FLASK_ENV": "production",
    "FLASK_DEBUG": "False"
}

# Default configuration for the Flask app
FLASK_CONFIG = {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": False  # Always False in production
}

# PythonAnywhere web app configuration template
WEB_APP_CONFIG_TEMPLATE = """
# PythonAnywhere Web App Configuration
# Copy these settings to your web app configuration

Source code: {project_path}
Working directory: {project_path}
WSGI configuration file: {project_path}/{wsgi_file}
Virtual environment: {venv_path}
"""

# Common issues and solutions
TROUBLESHOOTING = {
    "import_errors": {
        "problem": "Import errors in the web app",
        "solution": "Check that the project path is correctly added to sys.path in the WSGI file"
    },
    "module_not_found": {
        "problem": "Module not found errors",
        "solution": "Ensure all dependencies are installed in the virtual environment"
    },
    "permission_errors": {
        "problem": "Permission denied errors",
        "solution": "Check that PythonAnywhere has read permissions for your files"
    }
}