from fastapi import APIRouter
from google import genai
from app.config import settings

router = APIRouter()

client = genai.Client(api_key=settings.GEMINI_API_KEY)

@router.post("/chat")
def chat(data: dict):
    user_msg = data.get("message")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_msg
    )

    return {"reply": response.text}