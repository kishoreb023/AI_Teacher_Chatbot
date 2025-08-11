from deep_translator import GoogleTranslator
from langdetect import detect

def detect_lang(text):
    try:
        return detect(text)
    except:
        return "en"

def translate(text, target_lang):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except:
        return text

def pretty_lang_name(lang_code):
    mapping = {
        "en": "English",
        "hi": "Hindi",
        "te": "Telugu"
    }
    return mapping.get(lang_code, lang_code)
