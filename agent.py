
from google import genai
from groq import Groq

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GROQ_API_KEY,
    GROQ_MODEL
)

# Initialize Gemini if API key is available
gemini_client = None

if GEMINI_API_KEY:
    try:
        gemini_client = genai.Client(
            api_key=GEMINI_API_KEY
        )
    except Exception as error:
        print("Gemini initialization failed:", error)


# Initialize Groq if API key is available
groq_client = None

if GROQ_API_KEY:
    try:
        groq_client = Groq(
            api_key=GROQ_API_KEY
        )
    except Exception as error:
        print("Groq initialization failed:", error)


def ask_gemini(prompt):

    # Try Gemini first
    if gemini_client is not None:
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt
            )

            if response.text:
                print("Provider used: Gemini")
                return response.text

        except Exception as error:
            print("Gemini unavailable. Switching to Groq...")
            print("Gemini error:", error)

    # Use Groq as backup
    if groq_client is not None:
        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            answer = response.choices[0].message.content

            if answer:
                print("Provider used: Groq")
                return answer

        except Exception as error:
            print("Groq error:", error)

    return (
        "AI service is currently unavailable. "
        "Please check your Gemini and Groq API keys "
        "in Streamlit Cloud Secrets."
    )


