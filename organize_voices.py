import json
import re

def extract_language_name(locale_code):
    """Extract human-readable language name from locale code"""
    # Map of locale codes to language names
    language_map = {
        'af-ZA': 'Afrikaans',
        'am-ET': 'Amharic',
        'ar-AE': 'Arabic (UAE)',
        'ar-BH': 'Arabic (Bahrain)',
        'ar-DZ': 'Arabic (Algeria)',
        'ar-EG': 'Arabic (Egypt)',
        'ar-IQ': 'Arabic (Iraq)',
        'ar-JO': 'Arabic (Jordan)',
        'ar-KW': 'Arabic (Kuwait)',
        'ar-LB': 'Arabic (Lebanon)',
        'ar-LY': 'Arabic (Libya)',
        'ar-MA': 'Arabic (Morocco)',
        'ar-OM': 'Arabic (Oman)',
        'ar-QA': 'Arabic (Qatar)',
        'ar-SA': 'Arabic (Saudi Arabia)',
        'ar-SY': 'Arabic (Syria)',
        'ar-TN': 'Arabic (Tunisia)',
        'ar-YE': 'Arabic (Yemen)',
        'as-IN': 'Assamese',
        'az-AZ': 'Azerbaijani',
        'bg-BG': 'Bulgarian',
        'bn-BD': 'Bengali (Bangladesh)',
        'bn-IN': 'Bengali (India)',
        'bs-BA': 'Bosnian',
        'ca-ES': 'Catalan',
        'cs-CZ': 'Czech',
        'cy-GB': 'Welsh',
        'da-DK': 'Danish',
        'de-AT': 'German (Austria)',
        'de-CH': 'German (Switzerland)',
        'de-DE': 'German',
        'el-GR': 'Greek',
        'en-AU': 'English (Australia)',
        'en-CA': 'English (Canada)',
        'en-GB': 'English (UK)',
        'en-HK': 'English (Hong Kong)',
        'en-IE': 'English (Ireland)',
        'en-IN': 'English (India)',
        'en-KE': 'English (Kenya)',
        'en-NG': 'English (Nigeria)',
        'en-NZ': 'English (New Zealand)',
        'en-PH': 'English (Philippines)',
        'en-SG': 'English (Singapore)',
        'en-TZ': 'English (Tanzania)',
        'en-US': 'English (US)',
        'en-ZA': 'English (South Africa)',
        'es-AR': 'Spanish (Argentina)',
        'es-BO': 'Spanish (Bolivia)',
        'es-CL': 'Spanish (Chile)',
        'es-CO': 'Spanish (Colombia)',
        'es-CR': 'Spanish (Costa Rica)',
        'es-CU': 'Spanish (Cuba)',
        'es-DO': 'Spanish (Dominican Republic)',
        'es-EC': 'Spanish (Ecuador)',
        'es-ES': 'Spanish (Spain)',
        'es-GQ': 'Spanish (Equatorial Guinea)',
        'es-GT': 'Spanish (Guatemala)',
        'es-HN': 'Spanish (Honduras)',
        'es-MX': 'Spanish (Mexico)',
        'es-NI': 'Spanish (Nicaragua)',
        'es-PA': 'Spanish (Panama)',
        'es-PE': 'Spanish (Peru)',
        'es-PR': 'Spanish (Puerto Rico)',
        'es-PY': 'Spanish (Paraguay)',
        'es-SV': 'Spanish (El Salvador)',
        'es-US': 'Spanish (US)',
        'es-UY': 'Spanish (Uruguay)',
        'es-VE': 'Spanish (Venezuela)',
        'et-EE': 'Estonian',
        'eu-ES': 'Basque',
        'fa-IR': 'Persian',
        'fi-FI': 'Finnish',
        'fil-PH': 'Filipino',
        'fr-BE': 'French (Belgium)',
        'fr-CA': 'French (Canada)',
        'fr-CH': 'French (Switzerland)',
        'fr-FR': 'French',
        'ga-IE': 'Irish',
        'gl-ES': 'Galician',
        'gu-IN': 'Gujarati',
        'he-IL': 'Hebrew',
        'hi-IN': 'Hindi',
        'hr-HR': 'Croatian',
        'hu-HU': 'Hungarian',
        'hy-AM': 'Armenian',
        'id-ID': 'Indonesian',
        'is-IS': 'Icelandic',
        'it-IT': 'Italian',
        'iu-Cans-CA': 'Inuktitut (Syllabics)',
        'iu-Latn-CA': 'Inuktitut (Latin)',
        'ja-JP': 'Japanese',
        'jv-ID': 'Javanese',
        'ka-GE': 'Georgian',
        'kk-KZ': 'Kazakh',
        'km-KH': 'Khmer',
        'kn-IN': 'Kannada',
        'ko-KR': 'Korean',
        'lo-LA': 'Lao',
        'lt-LT': 'Lithuanian',
        'lv-LV': 'Latvian',
        'mk-MK': 'Macedonian',
        'ml-IN': 'Malayalam',
        'mn-MN': 'Mongolian',
        'mr-IN': 'Marathi',
        'ms-MY': 'Malay',
        'mt-MT': 'Maltese',
        'my-MM': 'Burmese',
        'nb-NO': 'Norwegian',
        'ne-NP': 'Nepali',
        'nl-BE': 'Dutch (Belgium)',
        'nl-NL': 'Dutch',
        'or-IN': 'Odia',
        'pa-IN': 'Punjabi',
        'pl-PL': 'Polish',
        'ps-AF': 'Pashto',
        'pt-BR': 'Portuguese (Brazil)',
        'pt-PT': 'Portuguese',
        'ro-RO': 'Romanian',
        'ru-RU': 'Russian',
        'si-LK': 'Sinhala',
        'sk-SK': 'Slovak',
        'sl-SI': 'Slovenian',
        'so-SO': 'Somali',
        'sq-AL': 'Albanian',
        'sr-Latn-RS': 'Serbian (Latin)',
        'sr-RS': 'Serbian',
        'su-ID': 'Sundanese',
        'sv-SE': 'Swedish',
        'sw-KE': 'Swahili (Kenya)',
        'sw-TZ': 'Swahili (Tanzania)',
        'ta-IN': 'Tamil (India)',
        'ta-LK': 'Tamil (Sri Lanka)',
        'ta-MY': 'Tamil (Malaysia)',
        'ta-SG': 'Tamil (Singapore)',
        'te-IN': 'Telugu',
        'th-TH': 'Thai',
        'tr-TR': 'Turkish',
        'uk-UA': 'Ukrainian',
        'ur-IN': 'Urdu (India)',
        'ur-PK': 'Urdu (Pakistan)',
        'uz-UZ': 'Uzbek',
        'vi-VN': 'Vietnamese',
        'wuu-CN': 'Wu Chinese',
        'yue-CN': 'Cantonese',
        'zh-CN': 'Chinese',
        'zh-CN-guangxi': 'Chinese (Guangxi)',
        'zh-CN-henan': 'Chinese (Henan)',
        'zh-CN-liaoning': 'Chinese (Liaoning)',
        'zh-CN-shaanxi': 'Chinese (Shaanxi)',
        'zh-CN-shandong': 'Chinese (Shandong)',
        'zh-CN-sichuan': 'Chinese (Sichuan)',
        'zh-HK': 'Chinese (Hong Kong)',
        'zh-TW': 'Chinese (Taiwan)',
        'zu-ZA': 'Zulu'
    }
    
    return language_map.get(locale_code, locale_code)

def extract_voice_name(voice_name):
    """Extract human-readable name from voice name"""
    # Remove locale prefix and suffix
    # Examples: en-US-JennyNeural -> Jenny
    #           zh-CN-XiaoxiaoNeural -> Xiaoxiao
    #           fr-FR-DeniseNeural -> Denise
    
    # Remove the locale prefix (e.g., en-US-)
    if '-' in voice_name:
        parts = voice_name.split('-')
        if len(parts) >= 3:
            # Take everything after the locale prefix
            name_parts = parts[2:]  # Skip locale parts
            # Join and remove Neural/Standard suffix
            full_name = '-'.join(name_parts)
            # Remove Neural/Standard suffix if present
            if full_name.endswith('Neural'):
                return full_name[:-6]  # Remove 'Neural'
            elif full_name.endswith('Standard'):
                return full_name[:-8]  # Remove 'Standard'
            else:
                return full_name
    return voice_name

def is_neural_voice(voice_name):
    """Check if voice is neural"""
    return 'Neural' in voice_name

def organize_voices():
    """Organize voices into 3-level hierarchy"""
    # Load the voices from the JSON file
    with open('all_voices.json', 'r', encoding='utf-8') as f:
        voices_data = json.load(f)
    
    # Create organized structure
    organized_voices = {}
    
    for locale, voices in voices_data.items():
        language = extract_language_name(locale)
        
        # Initialize language in organized structure
        if language not in organized_voices:
            organized_voices[language] = {
                'Neural': {},
                'Standard': {}
            }
        
        # Process each voice
        for voice in voices:
            voice_name = voice['name']
            human_name = extract_voice_name(voice_name)
            gender = voice.get('gender', 'Unknown')
            is_neural = is_neural_voice(voice_name)
            
            voice_type = 'Neural' if is_neural else 'Standard'
            
            # Add voice to the organized structure
            voice_info = {
                'name': voice_name,
                'gender': gender,
                'locale': locale
            }
            
            if human_name not in organized_voices[language][voice_type]:
                organized_voices[language][voice_type][human_name] = []
            
            organized_voices[language][voice_type][human_name].append(voice_info)
    
    # Save organized voices to a new JSON file
    with open('organized_voices.json', 'w', encoding='utf-8') as f:
        json.dump(organized_voices, f, ensure_ascii=False, indent=2)
    
    # Print summary
    total_languages = len(organized_voices)
    total_voices = 0
    
    for language, voice_types in organized_voices.items():
        for voice_type, names in voice_types.items():
            for name, voices in names.items():
                total_voices += len(voices)
    
    print(f"Organized {total_voices} voices across {total_languages} languages")
    print("Data saved to organized_voices.json")

if __name__ == '__main__':
    organize_voices()