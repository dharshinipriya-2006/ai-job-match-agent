
import os
import streamlit as st
from dotenv import load_dotenv

# Load local .env file in GitHub Codespaces
load_dotenv()


def get_setting(name, default=None):
    """Read settings from environment variables or Streamlit Secrets."""

    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


# Gemini configuration
GEMINI_API_KEY = get_setting("GEMINI_API_KEY")
GEMINI_MODEL = get_setting(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# Groq configuration
GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_MODEL = get_setting(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


# Validate API keys
if not GEMINI_API_KEY:
    raise ValueError(
        "Gemini API key is missing. Check Streamlit Secrets."
    )

if not GROQ_API_KEY:
    raise ValueError(
        "Groq API key is missing. Check Streamlit Secrets."
    )


