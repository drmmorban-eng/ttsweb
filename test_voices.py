import json

# Test the structure of the location_organized_voices.json file
with open('location_organized_voices.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("Total languages:", len(data))
print("First few languages:", list(data.keys())[:5])

# Check the structure for English
if 'English' in data:
    print("\nEnglish countries:", list(data['English'].keys()))
    if 'United States' in data['English']:
        print("US genders:", list(data['English']['United States'].keys()))
        print("US Female voices:", data['English']['United States']['Female'])
else:
    # Check what languages are available
    print("\nAvailable languages starting with A-F:")
    for lang in sorted(data.keys()):
        if lang[0].upper() in 'ABCDEF':
            print(f"  {lang}: {list(data[lang].keys())[:3]}")