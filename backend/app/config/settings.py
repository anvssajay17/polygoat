from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # Environment
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"

    # API
    API_V1_PREFIX: str = os.getenv("API_V1_PREFIX", "/api/v1")

    # CORS - Allow all localhost ports for development
    CORS_ORIGINS: str = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://localhost:5174,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:5174,http://127.0.0.1:3000"
    )

    # Hugging Face
    HUGGINGFACE_API_KEY: str = os.getenv("HUGGINGFACE_API_KEY", "")
    HUGGINGFACE_MODEL: str = os.getenv(
        "HUGGINGFACE_MODEL",
        "mistralai/Mistral-7B-Instruct-v0.2"
    )  # Accessible default model

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS_ORIGINS string to list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

    class Config:
        env_file = ".env"
        case_sensitive = True

_settings_instance = None

def get_settings() -> Settings:
    """Return settings instance (cleared cache for CORS updates)"""
    global _settings_instance
    # Don't cache in development to allow CORS changes without restart
    if os.getenv("ENVIRONMENT", "development") == "development":
        return Settings()
    if _settings_instance is None:
        _settings_instance = Settings()
    return _settings_instance
