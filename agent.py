
from google import genai
from groq import Groq

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GROQ_API_KEY,
    GROQ_MODEL
)

gemini_client = genai.Client(
    api_key=GEMINI_API_KEY
)

groq_client = Groq(
    api_key=GROQ_API_KEY
)


def ask_gemini(prompt):

    # Try Gemini first
    try:
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if response.text:
            print("Provider used: Gemini")
            return response.text

        raise ValueError("Empty Gemini response")

    except Exception as gemini_error:

        print("Gemini unavailable. Switching to Groq...")

        # Use Groq as backup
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

            raise ValueError("Empty Groq response")

        except Exception as groq_error:
            return (
                "Both AI providers failed.\n"
                f"Gemini: {gemini_error}\n"
                f"Groq: {groq_error}"
            )

