from google import genai


def ask_ai(question: str, api_key: str) -> str:
    if not api_key.strip():
        raise ValueError("A Gemini API key is required.")

    client = genai.Client(api_key=api_key.strip())
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
    )
    if response.text is None:
        raise RuntimeError("Gemini returned an empty response.")
    return response.text
