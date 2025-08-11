import os
from dotenv import load_dotenv
from utils import detect_lang, translate, pretty_lang_name
import google.generativeai as genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError('GEMINI_API_KEY not found in environment. Copy .env.example to .env and set your key.')

genai.configure(api_key=api_key)

def get_model():
    try:
        return genai.GenerativeModel("gemini-1.5-flash")
    except Exception as e:
        print("⚠️ Flash model not available, switching to Pro:", e)
        return genai.GenerativeModel("gemini-1.5-pro")

model = get_model()

print("📚 AI Teacher Chatbot — Gemini (CLI)")
print("Supports English, Hindi, Telugu.\n")

# Choose language first
lang_choice = input("Choose your language (English/Hindi/Telugu): ").strip()
lang_code = detect_lang(lang_choice)
lang_name = pretty_lang_name(lang_code)

print(f"✅ Language set to {lang_name}. Type 'exit' to quit.\n")

while True:
    user_input = input(f"Your {lang_name} Question: ").strip()
    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break
    try:
        prompt = f"You are a knowledgeable teacher. Explain clearly and give examples.\nQuestion: {user_input}"
        response = model.generate_content(prompt)
        answer = response.text

        if detect_lang(answer) != lang_code:
            answer = translate(answer, lang_code)

        print(f"{lang_name} Teacher:", answer)
    except Exception as e:
        if "quota" in str(e).lower():
            print("🚫 Quota limit reached. Please wait or switch to another model / upgrade plan.")
        else:
            print("Error generating answer:", e)
