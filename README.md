# AI Teacher Chatbot — Gemini

Multilingual teacher-style chatbot powered by Google Gemini (Generative AI).

## Features
- Supports English, Hindi, Telugu
- Responds in the same language as user input
- Structured teacher responses: Topic, Definition, Explanation, Example, Key Points, Practice Question
- CLI and Streamlit UI

## Setup
1. (Optional) create & activate virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate  # mac/linux
   venv\\Scripts\\activate   # windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and set your `GEMINI_API_KEY`.
4. Run CLI:
   ```bash
   python ai_teacher_bot.py
   ```
5. Run Streamlit UI:
   ```bash
   streamlit run streamlit_app.py
   ```

## Notes
- The `google-generativeai` SDK may have slightly different method names depending on the version. If `model.generate_content` does not exist, check SDK docs and replace with the appropriate call (e.g., `genai.generate_text` or `model.generate()` etc.).
- `googletrans` is used for convenience; in production, prefer Google Cloud Translate for stability.
