# PythonAnywhere Deployment Troubleshooting Guide

This guide addresses common issues when deploying the Edge TTS Web Application to PythonAnywhere.

## Common Issues and Solutions

### 1. Bootstrap Import Error

**Error Message:**
```
ImportError: cannot import name 'Bootstrap5' from 'flask_bootstrap'
```

**Solution:**
The version of flask-bootstrap on PythonAnywhere uses `Bootstrap` instead of `Bootstrap5`. The application has been updated to use the correct import:

```python
# Before (incorrect for PythonAnywhere)
from flask_bootstrap import Bootstrap5
bootstrap = Bootstrap5(app)

# After (correct for PythonAnywhere)
from flask_bootstrap import Bootstrap
bootstrap = Bootstrap(app)
```

### 2. Module Not Found Errors

**Error Message:**
```
ModuleNotFoundError: No module named 'edge_tts'
```

**Solution:**
Ensure all requirements are installed in your virtual environment:

```bash
# Activate your virtual environment
workon tts-engine

# Install requirements
pip install -r requirements.txt

# Or specifically for PythonAnywhere
pip install -r requirements_pythonanywhere.txt
```

### 3. Permission Errors

**Error Message:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
Check that PythonAnywhere has read permissions for your files:

```bash
# Check file permissions
ls -la

# Fix permissions if needed
chmod 644 *.py
chmod 755 templates/
```

### 4. WSGI Configuration Issues

**Error Message:**
```
Error running WSGI application
```

**Solution:**
Verify your WSGI configuration file (`tts_webapp_wsgi.py`):

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/your-project-folder'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import your Flask application
from tts_webapp import app as application

if __name__ == "__main__":
    application.run()
```

### 5. Audio Generation Failures

**Issue:**
No audio is generated or errors occur during TTS conversion.

**Solution:**
The free tier of PythonAnywhere has outbound network restrictions which may affect the edge-tts library since it needs to connect to Microsoft's services.

1. Check if your account has outbound network access
2. Consider upgrading to a paid plan if network restrictions are the issue
3. Test the edge-tts library in a PythonAnywhere console:
   ```bash
   workon tts-engine
   python -c "import edge_tts; print('edge-tts imported successfully')"
   ```

## Debugging Steps

### 1. Check Python Version Compatibility

```bash
# Check Python version
python --version

# PythonAnywhere typically supports Python 3.6+
```

### 2. Verify Virtual Environment

```bash
# List available virtual environments
lsvirtualenv

# Activate your environment
workon tts-engine

# Check installed packages
pip list
```

### 3. Test Imports

```bash
# In a PythonAnywhere console with your virtual environment activated
python -c "
import flask
import edge_tts
from flask_bootstrap import Bootstrap
print('All imports successful')
"
```

### 4. Check Error Logs

In the PythonAnywhere Web tab:
1. Scroll down to the "Log files" section
2. Check `error.log` for detailed error information
3. Check `access.log` for request information

## PythonAnywhere Specific Considerations

### Free vs Paid Accounts

- **Free accounts** have limited outbound network access, which may affect edge-tts
- **Paid accounts** have full outbound network access

### File Paths

PythonAnywhere uses specific file paths:
- Home directory: `/home/yourusername/`
- Virtual environments: `/home/yourusername/.virtualenvs/`
- Web apps: `/var/www/`

### Python Versions

PythonAnywhere typically supports:
- Python 3.6+
- Check available versions with: `ls /usr/bin/python*`

## Additional Resources

- [PythonAnywhere Help Pages](https://help.pythonanywhere.com/)
- [Debugging Import Errors](https://help.pythonanywhere.com/pages/DebuggingImportError/)
- [Flask Deployment on PythonAnywhere](https://help.pythonanywhere.com/pages/Flask/)