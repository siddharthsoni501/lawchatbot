import os
import google.generativeai as genai
from app.prompt_templates import SIMULATOR_PERSONA, MIGRATION_EXPLANATION_PROMPT, ZOMBIE_LAW_CHECKER_PROMPT

# Default API key loading from env for general use. The user must provide it in the UI or .env.
API_KEY = os.getenv("GEMINI_API_KEY", "")

def initialize_gemini(api_key: str):
    if api_key:
        genai.configure(api_key=api_key)

def get_judge_response(api_key: str, message_history: list) -> str:
    """Gets a response from the Gemini Courtroom Simulator."""
    try:
        initialize_gemini(api_key)
        model = genai.GenerativeModel('gemini-1.5-pro')
        # Prepend the persona to the first message or send as system instruction if supported
        full_prompt = f"{SIMULATOR_PERSONA}\n\nCounsel: {message_history[-1]['content']}\nJudge:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"[Judge is currently resting in chambers]: Authentication or API Error: {str(e)}"

def get_migration_explanation(api_key: str, mapping_details: str) -> str:
    try:
        initialize_gemini(api_key)
        model = genai.GenerativeModel('gemini-1.5-pro')
        prompt = MIGRATION_EXPLANATION_PROMPT.format(mapping_details=mapping_details)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"[SIMPLE MEANING]: Could not load explanation. (API Error: {str(e)})\n[RECOMMENDED ACTION]: Verify API Key."

def analyze_document(api_key: str, document_text: str) -> str:
    try:
        initialize_gemini(api_key)
        model = genai.GenerativeModel('gemini-1.5-pro')
        prompt = ZOMBIE_LAW_CHECKER_PROMPT.format(document_text=document_text)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Document scan failed. (API Error: {str(e)})"
