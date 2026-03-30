from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    gemini_api_key: str
    backend_cors_origins: List[str] = ["http://localhost:3000"]

    class Config:
        env_file = ".env"   # ✅ FIXED

settings = Settings()