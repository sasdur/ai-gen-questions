from google import genai
from config import GEMINI_API_KEY


def ask_ai(question: str) -> str:
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to the project .env file.")

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
    )
    if response.text is None:
        raise RuntimeError("Gemini returned an empty response.")
    return response.text
