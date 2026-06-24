"""Check available Gemini models."""

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ GOOGLE_API_KEY not set in .env")
    exit(1)

genai.configure(api_key=api_key)

print("🔍 Available Gemini Models:")
print("-" * 50)

try:
    models = genai.list_models()
    for model in models:
        if "generateContent" in model.supported_generation_methods:
            print(f"✅ {model.name}")
except Exception as e:
    print(f"Error: {e}")
