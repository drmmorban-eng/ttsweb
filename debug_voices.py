import json

# Test the structure of the location_organized_voices.json file
with open('location_organized_voices.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Check a specific path that should work
print("Checking English -> United States -> Female path:")
if 'English' in data:
    print("  English found")
    if 'United States' in data['English']:
        print("    United States found")
        if 'Female' in data['English']['United States']:
            print("      Female found")
            voices = data['English']['United States']['Female']
            print(f"        Number of voices: {len(voices)}")
            if voices:
                print(f"        First voice: {voices[0]}")
        else:
            print("      Female NOT found")
            print(f"      Available genders: {list(data['English']['United States'].keys())}")
    else:
        print("    United States NOT found")
        print(f"    Available countries: {list(data['English'].keys())}")
else:
    print("  English NOT found")
    print(f"  Available languages: {list(data.keys())[:10]}")  # First 10 languages