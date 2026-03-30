from fastapi import APIRouter
from app.Schemas import ChatRequest, ChatResponse
from app.gemini import get_chat_response

routers = APIRouter()
print("ROUTES LOADED")

@routers.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = get_chat_response(request.message)
    return ChatResponse(response=reply)