"""
Test script for fallback TTS engines
"""

def test_gtts():
    """Test gTTS engine"""
    try:
        from gtts import gTTS
        print("✓ gTTS imported successfully")
        
        # Test generation
        tts = gTTS("Hello, this is a test", lang="en")
        import io
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        print("✓ gTTS audio generation successful")
        return True
    except ImportError:
        print("✗ gTTS not installed. Install with: pip install gtts")
        return False
    except Exception as e:
        print(f"✗ gTTS test failed: {e}")
        return False

def test_pyttsx3():
    """Test pyttsx3 engine"""
    try:
        import pyttsx3
        print("✓ pyttsx3 imported successfully")
        
        # Test initialization
        engine = pyttsx3.init()
        print("✓ pyttsx3 engine initialized successfully")
        
        # Test basic functionality
        voices = engine.getProperty('voices')
        if voices:
            print(f"✓ pyttsx3 found {len(voices)} voices")
        else:
            print("⚠ pyttsx3 found no voices")
        
        return True
    except ImportError:
        print("✗ pyttsx3 not installed. Install with: pip install pyttsx3")
        return False
    except Exception as e:
        print(f"✗ pyttsx3 test failed: {e}")
        return False

def main():
    """Test all fallback engines"""
    print("Testing Fallback TTS Engines")
    print("=" * 30)
    
    gtts_ok = test_gtts()
    print()
    pyttsx3_ok = test_pyttsx3()
    print()
    
    if gtts_ok or pyttsx3_ok:
        print("At least one fallback engine is available!")
    else:
        print("No fallback engines are available.")
        print("Install fallback engines with: pip install gtts pyttsx3")

if __name__ == "__main__":
    main()