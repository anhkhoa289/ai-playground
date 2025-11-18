"""Anthropic Claude service for AI interactions"""

import anthropic
from typing import List, Dict
from app.config import settings


class ClaudeService:
    """Service for interacting with Anthropic Claude API"""

    def __init__(self):
        """Initialize Claude client"""
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.model = settings.anthropic_model

    def create_message(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 1024,
        temperature: float = 1.0,
        system: str = None
    ) -> Dict:
        """
        Create a message using Claude API

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0.0 to 1.0)
            system: Optional system prompt

        Returns:
            Dictionary with response and metadata
        """
        try:
            # Prepare system message
            system_prompt = system or "You are a helpful AI assistant with persistent memory. You can remember previous conversations and build upon them."

            # Create message
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt,
                messages=messages
            )

            # Extract response text
            response_text = response.content[0].text

            return {
                "response": response_text,
                "model": response.model,
                "tokens": {
                    "input": response.usage.input_tokens,
                    "output": response.usage.output_tokens,
                    "total": response.usage.input_tokens + response.usage.output_tokens
                },
                "stop_reason": response.stop_reason
            }

        except anthropic.APIError as e:
            raise Exception(f"Anthropic API error: {str(e)}")
        except Exception as e:
            raise Exception(f"Error creating message: {str(e)}")


# Global instance
claude_service = ClaudeService()
