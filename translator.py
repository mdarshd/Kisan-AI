from deep_translator import GoogleTranslator

LANGUAGE_CODES = {
    'Hindi': 'hi',
    'Tamil': 'ta',
    'Telugu': 'te',
    'Kannada': 'kn',
    'Bengali': 'bn',
    'Marathi': 'mr',
    'English': 'en'
}

def translate_diagnosis(text, target_language='Hindi'):
    if target_language == 'English':
        return text
    try:
        lang_code = LANGUAGE_CODES.get(target_language, 'hi')
        translated = GoogleTranslator(source='en', target=lang_code).translate(text)
        return translated
    except Exception as e:
        return f"Translation error: {str(e)}"

def translate_full_report(diagnosis, recommendation, target_language='Hindi'):
    if target_language == 'English':
        return diagnosis, recommendation
    translated_diagnosis = translate_diagnosis(diagnosis, target_language)
    translated_recommendation = translate_diagnosis(recommendation, target_language)
    return translated_diagnosis, translated_recommendation