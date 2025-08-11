import os
import streamlit as st
from dotenv import load_dotenv
from utils import detect_lang, translate, pretty_lang_name
import google.generativeai as genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("❌ GEMINI_API_KEY not found. Please set it in your .env file.")
    st.stop()

genai.configure(api_key=api_key)

# Model setup
def get_model():
    try:
        return genai.GenerativeModel("gemini-1.5-flash")
    except Exception as e:
        st.warning(f"⚠️ Flash model not available, switching to Pro: {e}")
        return genai.GenerativeModel("gemini-1.5-pro")

model = get_model()

# Streamlit page config
st.set_page_config(page_title="AI Teacher Chatbot", page_icon="📚", layout="centered")

# 🎨 Custom CSS for beauty + readability
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #f5f7fa, #c3cfe2);
        font-family: 'Segoe UI', sans-serif;
        color: #1f1f1f;
    }
    .title {
        text-align: center;
        font-size: 36px;
        color: #003366;
        padding: 12px;
        border-radius: 10px;
        background-color: rgba(255, 255, 255, 0.85);
        margin-bottom: 20px;
        font-weight: bold;
    }
    .question-box {
        background-color: #ffe4b5;
        padding: 12px;
        border-radius: 10px;
        margin: 10px 0;
        border: 1px solid #ffca8a;
        color: #4a2e00;
        font-weight: 500;
    }
    .answer-box {
        background-color: #ffffff;
        padding: 12px;
        border-radius: 10px;
        margin: 10px 0;
        border: 1px solid #99ccff;
        color: #000000;
        font-size: 16px;
        line-height: 1.5;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    }
    .footer {
        text-align: center;
        color: #555;
        font-size: 14px;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">📚 AI Teacher Chatbot</div>', unsafe_allow_html=True)
st.write("### Supports English, Hindi, Telugu — Ask me educational questions and I'll explain like a teacher!")

# Language selection
lang_choice = st.selectbox("🌍 Choose your language", ["English", "Hindi", "Telugu"])
lang_code = detect_lang(lang_choice)
lang_name = pretty_lang_name(lang_code)

# Question input
question = st.text_area(f"📝 Enter your {lang_name} question:")

if st.button("💡 Get Answer"):
    if not question.strip():
        st.warning("⚠️ Please enter a question.")
    else:
        with st.spinner("🤔 Thinking..."):
            try:
                prompt = f"You are a knowledgeable teacher. Explain clearly and give examples.\nQuestion: {question}"
                response = model.generate_content(prompt)
                answer = response.text

                # Translate if needed
                if detect_lang(answer) != lang_code:
                    answer = translate(answer, lang_code)

                # Display with style
                st.markdown(f'<div class="question-box"><b>👩‍🎓 You:</b> {question}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="answer-box"><b>👨‍🏫 {lang_name} Teacher:</b> {answer}</div>', unsafe_allow_html=True)
            except Exception as e:
                if "quota" in str(e).lower():
                    st.error("🚫 Quota limit reached. Please wait or upgrade your Gemini plan.")
                else:
                    st.error(f"❌ Error generating answer: {e}")

# Footer
st.markdown('<div class="footer">💖 Made with Google Gemini & Streamlit</div>', unsafe_allow_html=True)
