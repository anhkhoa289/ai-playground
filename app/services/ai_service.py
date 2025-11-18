"""AI Service - Abstraction layer for multiple AI providers"""

from typing import List, Dict
from app.config import settings
from app.services.claude_service import claude_service
from app.services.gemini_service import get_gemini_service


class AIService:
    """Unified service for AI interactions across multiple providers"""

    def __init__(self):
        """Initialize AI service based on configured provider"""
        self.provider = settings.ai_provider.lower()

        if self.provider == "claude":
            if not settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is required when using Claude provider")
            self.service = claude_service
        elif self.provider == "gemini":
            if not settings.gemini_api_key:
                raise ValueError("GEMINI_API_KEY is required when using Gemini provider")
            self.service = get_gemini_service()
        else:
            raise ValueError(f"Invalid AI provider: {self.provider}. Must be 'claude' or 'gemini'")

    def create_message(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 1024,
        temperature: float = 1.0,
        system: str = None
    ) -> Dict:
        """
        Create a message using the configured AI provider

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            system: Optional system prompt

        Returns:
            Dictionary with response and metadata
        """
        return self.service.create_message(
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system
        )

    def get_provider_name(self) -> str:
        """Get the name of the current AI provider"""
        return self.provider


# Global instance
ai_service = AIService()
