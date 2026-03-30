from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import routers
from app.config import settings

app = FastAPI(title="Chatbot API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(routers, prefix="/api")

# ✅ Root route (IMPORTANT)
@app.get("/Api/chat")
def home():
    return {"message": "Server is running 🚀"}