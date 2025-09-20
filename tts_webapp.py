from flask import Flask, request, render_template, jsonify, Response
import edge_tts
import asyncio
import base64
import json
import os

app = Flask(__name__)

app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')

# Try to import gTTS as a fallback TTS engine
try:
    from gtts import gTTS
    GtTS_AVAILABLE = True
except ImportError:
    GtTS_AVAILABLE = False
    print("gTTS not available. Install with: pip install gtts")

# Try to import pyttsx3 as another fallback (local TTS)
try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False
    print("pyttsx3 not available. Install with: pip install pyttsx3")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/voices')
def voices():
    # Load voices from the location organized JSON file
    try:
        with open('location_organized_voices.json', 'r', encoding='utf-8') as f:
            location_organized_voices = json.load(f)
        return jsonify(location_organized_voices)
    except FileNotFoundError:
        # Fallback to organized voices if JSON file doesn't exist
        try:
            with open('organized_voices.json', 'r', encoding='utf-8') as f:
                organized_voices = json.load(f)
            return jsonify(organized_voices)
        except FileNotFoundError:
            # Fallback to original voices if JSON file doesn't exist
            try:
                with open('all_voices.json', 'r', encoding='utf-8') as f:
                    all_voices = json.load(f)
                return jsonify(all_voices)
            except FileNotFoundError:
                # Fallback to common voices if JSON file doesn't exist
                COMMON_VOICES = {
                    'en-US-JennyNeural': 'English (US) - Jenny',
                    'en-US-GuyNeural': 'English (US) - Guy',
                    'en-GB-SoniaNeural': 'English (UK) - Sonia',
                    'en-GB-RyanNeural': 'English (UK) - Ryan',
                    'es-ES-ElviraNeural': 'Spanish - Elvira',
                    'fr-FR-DeniseNeural': 'French - Denise',
                    'de-DE-KatjaNeural': 'German - Katja',
                    'it-IT-ElsaNeural': 'Italian - Elsa',
                    'pt-BR-FranciscaNeural': 'Portuguese - Francisca',
                    'ar-EG-SalmaNeural': 'Arabic (Egypt) - Salma',
                    'zh-CN-XiaoxiaoNeural': 'Chinese - Xiaoxiao',
                    'ja-JP-NanamiNeural': 'Japanese - Nanami'
                }
                return jsonify(COMMON_VOICES)

@app.route('/tts', methods=['POST'])
def text_to_speech():
    data = request.get_json()
    text = data.get('text', '')
    voice = data.get('voice', 'en-US-JennyNeural')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    # Try edge-tts first
    try:
        # Generate speech using edge-tts
        async def generate_audio():
            communicate = edge_tts.Communicate(text, voice)
            audio_data = b""
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_data += chunk["data"]
            return audio_data
        
        # Run the async function
        audio_data = asyncio.run(generate_audio())
        
        # Return audio as base64
        audio_base64 = base64.b64encode(audio_data).decode('utf-8')
        return jsonify({
            'audio': audio_base64,
            'text': text,
            'engine': 'edge-tts'
        })
    except Exception as e:
        # More specific error handling for network issues
        error_msg = str(e)
        if "Network is unreachable" in error_msg or "api.msedgeservices.com" in error_msg:
            # Try fallback TTS engines
            return try_fallback_tts_engines(text, voice, error_msg)
        else:
            return jsonify({'error': f'TTS generation failed: {error_msg}'}), 500

def try_fallback_tts_engines(text, voice, original_error):
    """Try fallback TTS engines when edge-tts fails"""
    
    # Try gTTS as fallback
    if GtTS_AVAILABLE:
        try:
            print("Trying gTTS as fallback...")
            # Extract language from voice (e.g., en-US from en-US-JennyNeural)
            lang = voice.split('-')[0].lower()
            if '-' in voice:
                lang += '-' + voice.split('-')[1][:2].lower()
            
            tts = gTTS(text, lang=lang)
            import io
            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            audio_data = audio_buffer.read()
            
            audio_base64 = base64.b64encode(audio_data).decode('utf-8')
            return jsonify({
                'audio': audio_base64,
                'text': text,
                'engine': 'gTTS',
                'warning': 'Using fallback TTS engine due to network issues with Edge TTS'
            })
        except Exception as gTTS_error:
            print(f"gTTS fallback failed: {gTTS_error}")
    
    # Try pyttsx3 as another fallback
    if PYTTSX3_AVAILABLE:
        try:
            print("Trying pyttsx3 as fallback...")
            engine = pyttsx3.init()
            
            # Save to file and read back
            import tempfile
            import os
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
                temp_filename = tmp_file.name
            
            engine.save_to_file(text, temp_filename)
            engine.runAndWait()
            
            with open(temp_filename, 'rb') as f:
                audio_data = f.read()
            
            os.unlink(temp_filename)  # Clean up temp file
            
            audio_base64 = base64.b64encode(audio_data).decode('utf-8')
            return jsonify({
                'audio': audio_base64,
                'text': text,
                'engine': 'pyttsx3',
                'warning': 'Using fallback TTS engine due to network issues with Edge TTS'
            })
        except Exception as pyttsx3_error:
            print(f"pyttsx3 fallback failed: {pyttsx3_error}")
    
    # If all fallbacks fail, return error
    return jsonify({
        'error': f'Network connectivity issue: Unable to reach Microsoft Edge TTS services. '
                 f'Original error: {original_error}. '
                 f'Also tried fallback engines but they are not available or failed.',
        'solution': 'To fix this issue:\n'
                   '1. Check your network connectivity\n'
                   '2. If deploying on PythonAnywhere free tier, consider upgrading to paid tier\n'
                   '3. Install fallback TTS engines: pip install gtts pyttsx3'
    }), 503

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)