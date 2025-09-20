import asyncio
import edge_tts
import json

async def generate_voices_json():
    voices = await edge_tts.list_voices()
    
    # Group voices by locale
    voices_by_locale = {}
    for voice in voices:
        locale = voice["Locale"]
        if locale not in voices_by_locale:
            voices_by_locale[locale] = []
        voices_by_locale[locale].append({
            "name": voice.get("ShortName", ""),
            "gender": voice.get("Gender", ""),
            "display_name": f"{voice.get('Locale', '')} - {voice.get('ShortName', '')} ({voice.get('Gender', '')})"
        })
    
    # Sort locales and voices
    sorted_voices = {}
    for locale in sorted(voices_by_locale.keys()):
        sorted_voices[locale] = sorted(voices_by_locale[locale], key=lambda x: x["name"])
    
    # Save to JSON file
    with open("all_voices.json", "w", encoding="utf-8") as f:
        json.dump(sorted_voices, f, indent=2, ensure_ascii=False)
    
    print(f"Generated all_voices.json with {len(voices)} voices across {len(sorted_voices)} locales")
    
    # Also generate a simple list of all voice names
    all_voice_names = [voice["ShortName"] for voice in voices if "ShortName" in voice]
    with open("voice_names.txt", "w", encoding="utf-8") as f:
        for name in sorted(all_voice_names):
            f.write(f"{name}\n")
    
    print(f"Generated voice_names.txt with {len(all_voice_names)} voice names")

if __name__ == "__main__":
    asyncio.run(generate_voices_json())