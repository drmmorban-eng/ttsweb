---
title: Real-Time TTS Engine
emoji: 🔊
colorFrom: green
colorTo: blue
sdk: docker
app_file: tts_webapp.py  # <-- تم التعديل هنا
pinned: false
---

# Edge-TTS API Engine

This is a simple Flask API that uses the `edge-tts` library to generate high-quality text-to-speech audio and timing data (VTT).

**Endpoint:** `/generate-tts`
**Method:** `POST`
**Body:** `{ "text": "Your text here" }`

# Edge TTS Web Application

A web-based text-to-speech application using Microsoft Edge's TTS technology.

## Features

- Convert text to speech using edge-tts
- Multiple voice options
- Web-based interface
- REST API for integration
- Fallback TTS engines for network issues

## Installation

1. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   python tts_webapp.py
   ```

3. Open your browser and navigate to `http://127.0.0.1:5000`

## Network Connectivity Issues

If you encounter network connectivity issues with Edge TTS:

```
Error: Cannot connect to host api.msedgeservices.com:443 ssl:<ssl.SSLContext object at 0x73eb48077b40> [Network is unreachable]
```

See our comprehensive troubleshooting guide: [COMPREHENSIVE_TROUBLESHOOTING.md](COMPREHENSIVE_TROUBLESHOOTING.md)

### Quick Solutions:

1. **Install fallback TTS engines**:
   ```
   pip install gtts pyttsx3
   ```
   The application will automatically use these if Edge TTS fails.

2. **Run network diagnostics**:
   ```
   python network_test.py
   ```

3. **If deploying on PythonAnywhere free tier**: Upgrade to a paid account for unrestricted outbound network access.

## Deployment

### Deploying to PythonAnywhere

To deploy this application to PythonAnywhere:

1. Upload all files to PythonAnywhere (using Git clone or direct upload)
2. Create a virtual environment:
   ```
   mkvirtualenv tts-engine --python=/usr/bin/python3.9
   ```
3. Install requirements in the virtual environment:
   ```
   pip install -r requirements.txt
   ```
4. Configure the web app in PythonAnywhere:
   - Set the WSGI configuration file to `tts_webapp_wsgi.py`
   - Set the virtual environment path
   - Reload the web application

For detailed deployment instructions, see [DEPLOYMENT_PYTHONANYWHERE.md](DEPLOYMENT_PYTHONANYWHERE.md)

## Usage

### Web Interface

1. Enter text in the text area
2. Select a voice from the dropdown
3. Click "Convert to Speech"
4. Listen to the generated audio

### API Endpoints

#### Convert Text to Speech

```
POST /tts
```

Request body:
```json
{
  "text": "Hello, world!",
  "voice": "en-US-JennyNeural"
}
```

Response:
```json
{
  "audio": "base64_encoded_audio_data",
  "text": "Hello, world!"
}
```

#### Get Available Voices

```
GET /voices
```

Response:
```json
{
  "en-US": "en-US-JennyNeural",
  "en-GB": "en-GB-SoniaNeural",
  // ... more voices
}
```

## Supported Languages

- English (US and UK)
- Spanish
- French
- German
- Italian
- Portuguese
- Arabic
- Chinese
- Japanese

## Dependencies

- Flask
- edge-tts
- gtts (fallback)
- pyttsx3 (fallback)

## License

MIT
