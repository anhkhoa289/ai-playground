"""Configuration settings for the application"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # API Settings
    app_name: str = "AI Playground"
    app_version: str = "0.1.0"
    debug: bool = False

    # AI Provider Settings ('claude' or 'gemini')
    ai_provider: str = "claude"

    # Anthropic Settings
    anthropic_api_key: Optional[str] = None
    anthropic_model: str = "claude-3-5-sonnet-20241022"

    # Google Gemini Settings
    gemini_api_key: Optional[str] = None
    gemini_model: str = "gemini-2.0-flash-exp"

    # Memori Settings
    memori_enabled: bool = True
    memori_db_url: str = "sqlite:///./memori.db"

    # CORS Settings
    cors_origins: list = ["*"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()
