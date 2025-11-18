"""Google Gemini service for AI interactions"""

import google.generativeai as genai
from typing import List, Dict
from app.config import settings


class GeminiService:
    """Service for interacting with Google Gemini API"""

    def __init__(self):
        """Initialize Gemini client"""
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is required when using Gemini provider")

        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel(settings.gemini_model)

    def create_message(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 1024,
        temperature: float = 1.0,
        system: str = None
    ) -> Dict:
        """
        Create a message using Gemini API

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0.0 to 2.0 for Gemini)
            system: Optional system prompt

        Returns:
            Dictionary with response and metadata
        """
        try:
            # Prepare generation config
            generation_config = genai.types.GenerationConfig(
                max_output_tokens=max_tokens,
                temperature=temperature,
            )

            # Convert messages to Gemini format
            # Gemini uses 'user' and 'model' roles
            gemini_messages = []
            for msg in messages:
                role = "model" if msg["role"] == "assistant" else "user"
                gemini_messages.append({
                    "role": role,
                    "parts": [msg["content"]]
                })

            # Add system instruction if provided
            system_instruction = system or "You are a helpful AI assistant with persistent memory. You can remember previous conversations and build upon them."

            # Create chat with system instruction
            chat = self.model.start_chat(
                history=gemini_messages[:-1] if len(gemini_messages) > 1 else []
            )

            # Send the last message
            last_message = gemini_messages[-1]["parts"][0]
            response = chat.send_message(
                last_message,
                generation_config=generation_config
            )

            # Extract response text
            response_text = response.text

            # Estimate tokens (Gemini doesn't provide exact token count in same way)
            input_tokens = sum(len(msg["content"].split()) for msg in messages)
            output_tokens = len(response_text.split())

            return {
                "response": response_text,
                "model": settings.gemini_model,
                "tokens": {
                    "input": input_tokens,
                    "output": output_tokens,
                    "total": input_tokens + output_tokens
                },
                "stop_reason": "complete"
            }

        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")


# Global instance (lazy initialization)
_gemini_service = None


def get_gemini_service() -> GeminiService:
    """Get or create Gemini service instance"""
    global _gemini_service
    if _gemini_service is None:
        _gemini_service = GeminiService()
    return _gemini_service
