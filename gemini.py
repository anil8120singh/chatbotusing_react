from google import genai
from app.config import settings

# Client initialize
client = genai.Client(api_key=settings.gemini_api_key)

def get_chat_response(message: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",   # ✅ latest fast model
            contents=message
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"