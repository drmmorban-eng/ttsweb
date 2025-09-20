import asyncio
import edge_tts

async def get_voices_detailed():
    voices = await edge_tts.list_voices()
    
    # Group voices by locale
    voices_by_locale = {}
    for voice in voices:
        locale = voice["Locale"]
        if locale not in voices_by_locale:
            voices_by_locale[locale] = []
        voices_by_locale[locale].append(voice)
    
    # Sort locales alphabetically
    sorted_locales = sorted(voices_by_locale.keys())
    
    print("Available Edge TTS Voices")
    print("=" * 50)
    print(f"Total locales: {len(sorted_locales)}")
    print(f"Total voices: {len(voices)}")
    print("=" * 50)
    
    # Print voices organized by locale
    for locale in sorted_locales:
        print(f"\n{locale}:")
        locale_voices = voices_by_locale[locale]
        # Sort voices by name
        sorted_voices = sorted(locale_voices, key=lambda x: x["ShortName"])
        
        for voice in sorted_voices:
            short_name = voice.get('ShortName', 'Unknown')
            gender = voice.get('Gender', 'Unknown')
            print(f"  • {short_name} ({gender})")

if __name__ == "__main__":
    asyncio.run(get_voices_detailed())