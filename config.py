

import os
from dotenv import load_dotenv

load_dotenv()

# Primary AI provider
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# Backup AI provider
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

if not GEMINI_API_KEY:
    raise ValueError("Gemini API key is missing.")

if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing.")
