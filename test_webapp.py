import requests
import json
import base64

def test_tts_webapp():
    # Test the TTS endpoint
    url = "http://127.0.0.1:5000/tts"
    
    # Test data
    data = {
        "text": "Hello, this is a test of the Edge TTS web application. We can convert text to speech in multiple languages.",
        "voice": "en-US-JennyNeural"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print("Testing TTS web application...")
        response = requests.post(url, data=json.dumps(data), headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            print("✓ Success! Received response from TTS web app.")
            print(f"Response keys: {list(result.keys())}")
            
            # Check if audio data is present
            if "audio" in result:
                print(f"✓ Audio data received (length: {len(result['audio'])} characters)")
                # Decode and save the audio file
                audio_data = base64.b64decode(result["audio"])
                with open("webapp_test_output.mp3", "wb") as f:
                    f.write(audio_data)
                print("✓ Audio saved as webapp_test_output.mp3")
            
            print("\nTest completed successfully!")
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to the TTS web app. Make sure it's running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"✗ Error: {e}")

def test_voices_endpoint():
    # Test the voices endpoint
    url = "http://127.0.0.1:5000/voices"
    
    try:
        print("\nTesting voices endpoint...")
        response = requests.get(url)
        
        if response.status_code == 200:
            voices = response.json()
            print("✓ Success! Received voices list.")
            print(f"Available voices: {len(voices)}")
            # Print first 3 voices
            for i, (voice_id, voice_name) in enumerate(voices.items()):
                if i < 3:
                    print(f"  - {voice_id}: {voice_name}")
            print("...")
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to the TTS web app.")
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    test_tts_webapp()
    test_voices_endpoint()