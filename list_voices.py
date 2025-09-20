import asyncio
import edge_tts

async def list_voices():
    voices = await edge_tts.list_voices()
    
    print("Available voices:")
    print("=================")
    
    # Group voices by locale
    voices_by_locale = {}
    for voice in voices:
        locale = voice["Locale"]
        if locale not in voices_by_locale:
            voices_by_locale[locale] = []
        voices_by_locale[locale].append(voice)
    
    # Print voices organized by locale
    for locale, locale_voices in voices_by_locale.items():
        print(f"\n{locale}:")
        for voice in locale_voices:
            # Print available keys for debugging
            keys = list(voice.keys())
            short_name = voice.get('ShortName', 'Unknown')
            friendly_name = voice.get('FriendlyName', 'Unknown')
            print(f"  - {short_name}: {friendly_name}")
            # Print first voice with all keys for reference
            if locale_voices.index(voice) == 0:
                print(f"    Available keys: {keys}")

if __name__ == "__main__":
    asyncio.run(list_voices())