# Network Connectivity Issues with Edge TTS

## Problem
You're encountering this error:
```
Error: Cannot connect to host api.msedgeservices.com:443 ssl:<ssl.SSLContext object at 0x73eb48077b40> [Network is unreachable]
```

## Root Causes

1. **PythonAnywhere Free Tier Restrictions**: The free tier has outbound network restrictions that prevent connecting to external APIs like Microsoft's Edge TTS service.

2. **Firewall/Proxy Issues**: Your network environment might be blocking outbound connections to Microsoft's services.

3. **DNS Resolution Problems**: The domain `api.msedgeservices.com` might not be resolvable from your environment.

## Solutions

### Solution 1: Upgrade PythonAnywhere Account
If you're deploying on PythonAnywhere's free tier, upgrade to a paid account which has unrestricted outbound network access.

### Solution 2: Install Fallback TTS Engines
The application now includes fallback TTS engines that work locally without network connectivity:

1. **gTTS** (Google TTS) - Requires internet but uses different endpoints
2. **pyttsx3** - Works completely offline

Install them with:
```bash
pip install gtts pyttsx3
```

### Solution 3: Network Troubleshooting
Run the network diagnostic script to identify the specific issue:
```bash
python network_test.py
```

### Solution 4: Local Development Environment
For local development, ensure your network allows outbound HTTPS connections to Microsoft services.

## Testing Your Network
Use the provided [network_test.py](file:///d:/Qoder/tts%20engine/network_test.py) script to diagnose connectivity issues:
```bash
python network_test.py
```

This will test:
1. DNS resolution
2. Socket connectivity
3. SSL connection
4. Actual edge-tts functionality

## Fallback Engine Behavior
The updated application will automatically try fallback engines in this order:
1. edge-tts (primary, requires network)
2. gTTS (fallback, requires network but different endpoints)
3. pyttsx3 (offline fallback)

If all engines fail, you'll get a detailed error message with specific troubleshooting steps.