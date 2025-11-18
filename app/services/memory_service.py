"""Memori service for persistent memory management"""

from typing import Optional
from app.config import settings


class MemoryService:
    """Service for managing persistent memory with Memori"""

    def __init__(self):
        """Initialize Memori service"""
        self.enabled = settings.memori_enabled
        self.memori = None

        if self.enabled:
            try:
                from memori import Memori

                # Initialize Memori with conscious ingest for intelligent memory
                self.memori = Memori(
                    conscious_ingest=True,
                    db_url=settings.memori_db_url
                )

                # Enable Memori to intercept LLM calls
                self.memori.enable()

                print(f"✓ Memori initialized with database: {settings.memori_db_url}")
            except ImportError:
                print("Warning: memorisdk not installed. Memory features disabled.")
                self.enabled = False
            except Exception as e:
                print(f"Warning: Failed to initialize Memori: {str(e)}")
                self.enabled = False

    def is_enabled(self) -> bool:
        """Check if Memori is enabled and working"""
        return self.enabled and self.memori is not None

    def set_user_context(self, user_id: str, session_id: Optional[str] = None):
        """
        Set user context for memory isolation

        Args:
            user_id: User identifier
            session_id: Optional session identifier
        """
        if not self.is_enabled():
            return

        # Memori automatically handles user context through the LLM calls
        # Additional context metadata can be added here if needed
        pass

    def clear_memory(self, user_id: str):
        """
        Clear memory for a specific user

        Args:
            user_id: User identifier
        """
        if not self.is_enabled():
            return

        # Implementation for clearing user memory
        # This would require Memori API support for memory management
        pass


# Global instance
memory_service = MemoryService()
