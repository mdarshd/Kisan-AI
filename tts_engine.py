from gtts import gTTS
import io

LANGUAGE_CODES = {
    'Hindi': 'hi',
    'Tamil': 'ta',
    'Telugu': 'te',
    'Kannada': 'kn',
    'Bengali': 'bn',
    'Marathi': 'mr',
    'English': 'en'
}

def text_to_speech(text, language='Hindi'):
    try:
        lang_code = LANGUAGE_CODES.get(language, 'hi')
        tts = gTTS(text=text, lang=lang_code, slow=False)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return audio_buffer.read()
    except Exception as e:
        print(f"TTS error: {str(e)}")
        return None