# Deploying Edge TTS Web App to PythonAnywhere

This guide will help you deploy your Edge TTS web application to PythonAnywhere.

## Prerequisites

1. A PythonAnywhere account (free or paid tier)
2. Your project files ready for deployment

## Important Fix for Bootstrap Compatibility

PythonAnywhere uses a specific version of flask-bootstrap that requires using `Bootstrap` instead of `Bootstrap5`. The application has been updated with the correct import:

```python
# Corrected import for PythonAnywhere compatibility
from flask_bootstrap import Bootstrap
bootstrap = Bootstrap(app)
```

## Step-by-Step Deployment Guide

### 1. Prepare Your Files

Before uploading, make sure you have the following files in your project directory:
- `tts_webapp.py` (your main Flask application with Bootstrap fix)
- `tts_webapp_wsgi.py` (WSGI configuration file for PythonAnywhere)
- `requirements_pythonanywhere.txt` (dependencies for PythonAnywhere)
- `templates/` directory with your HTML files
- Any JSON data files (`all_voices.json`, `organized_voices.json`, etc.)

### 2. Upload Files to PythonAnywhere

#### Option A: Using Git (Recommended)

1. Push your code to a Git repository (GitHub, GitLab, etc.)
2. Log in to PythonAnywhere
3. Open a Bash console
4. Clone your repository:
   ```bash
   git clone https://github.com/yourusername/your-repo-name.git
   cd your-repo-name
   ```

#### Option B: Direct Upload

1. Log in to PythonAnywhere
2. Go to the "Files" tab
3. Navigate to your home directory
4. Upload your files using the upload button
5. Create directories as needed (e.g., templates/)

### 3. Set Up a Virtual Environment

1. Open a Bash console on PythonAnywhere
2. Create a virtual environment:
   ```bash
   mkvirtualenv tts-engine --python=/usr/bin/python3.9
   ```
   (You can use a different Python version if needed)

3. Install dependencies:
   ```bash
   pip install -r requirements_pythonanywhere.txt
   ```

### 4. Configure the Web Application

1. Go to the "Web" tab in PythonAnywhere
2. Click "Add a new web app"
3. Choose "Manual configuration" (not the Flask auto-config)
4. Select the Python version you used for your virtual environment
5. Click "Next" to complete the setup

### 5. Configure Web App Settings

After creating the web app, you'll need to modify its configuration:

1. In the "Code" section:
   - Set the **Source code** path to your project directory
   - Set the **WSGI configuration file** path to your `tts_webapp_wsgi.py` file

2. In the "Virtualenv" section:
   - Set the path to your virtual environment (e.g., `/home/yourusername/.virtualenvs/tts-engine`)

3. In the "Static files" section:
   - Add a static file mapping:
     - URL: `/static/`
     - Path: `/home/yourusername/your-project-folder/static/`
   - (If you don't have a static folder, you can skip this or create one for CSS/JS files)

### 6. Update WSGI Configuration

Make sure your WSGI file (`tts_webapp_wsgi.py`) is correctly configured:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/your-project-folder'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from tts_webapp import app as application

if __name__ == "__main__":
    application.run()
```

Replace `yourusername` and `your-project-folder` with your actual PythonAnywhere username and project folder name.

### 7. Install System Dependencies (if needed)

The edge-tts library might require additional system dependencies. If you encounter issues:

1. Check if you need to install system packages:
   ```bash
   # In a Bash console
   pip install edge-tts
   ```

2. If there are issues with audio libraries, you might need to install system packages:
   ```bash
   # This is usually not needed for edge-tts, but if required:
   # Contact PythonAnywhere support for system-level installations
   ```

### 8. Reload the Web Application

1. Go back to the "Web" tab
2. Click the "Reload" button for your web app
3. Wait for the reload to complete

### 9. Test Your Application

1. Visit your application at: `https://yourusername.pythonanywhere.com`
2. Test the TTS functionality

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure your paths are correctly set in the WSGI file
2. **Module not found**: Ensure all dependencies are installed in your virtual environment
3. **Permission errors**: Check that PythonAnywhere has read permissions for your files
4. **Audio generation issues**: The edge-tts library should work on PythonAnywhere, but if you encounter issues, contact their support
5. **Bootstrap import error**: The application has been updated to use the correct Bootstrap import for PythonAnywhere

### Checking Error Logs

1. In the "Web" tab, scroll down to the "Log files" section
2. Check `error.log` and `access.log` for any issues
3. You can also check the server logs for more detailed information

### Debugging Steps

1. **Verify virtual environment**:
   ```bash
   workon tts-engine  # or whatever you named your virtual environment
   python -c "import edge_tts; print('edge-tts imported successfully')"
   ```

2. **Test your Flask app locally**:
   ```bash
   python tts_webapp.py
   ```

## Notes

- The free tier of PythonAnywhere has some limitations on outbound network access, which might affect the edge-tts library since it needs to connect to Microsoft's services
- If you encounter network restrictions, consider upgrading to a paid plan
- Make sure your secret key in the Flask app is changed for production use

## Useful Links

- [PythonAnywhere Help Pages](https://help.pythonanywhere.com/)
- [Flask Deployment on PythonAnywhere](https://help.pythonanywhere.com/pages/Flask/)