"""Chat router for conversational AI endpoints"""

from fastapi import APIRouter, HTTPException
from app.models import ChatRequest, ChatResponse
from app.services.ai_service import ai_service
from app.services.memory_service import memory_service
from app.config import settings
from typing import List, Dict
import uuid

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message to the AI assistant

    The assistant uses Claude or Gemini (configured via AI_PROVIDER) with persistent memory via Memori.
    Previous conversations are automatically recalled and used as context.
    """
    try:
        # Generate session ID if not provided
        session_id = request.session_id or str(uuid.uuid4())

        # Set user context for memory isolation
        if memory_service.is_enabled():
            memory_service.set_user_context(request.user_id, session_id)

        # Prepare messages for AI
        messages: List[Dict[str, str]] = [
            {"role": "user", "content": request.message}
        ]

        # Create message with AI service (Memori will auto-inject context)
        result = ai_service.create_message(
            messages=messages,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        # Return response
        return ChatResponse(
            response=result["response"],
            user_id=request.user_id,
            session_id=session_id,
            model=result["model"],
            tokens_used=result["tokens"]["total"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def chat_health():
    """Check chat service health"""
    return {
        "status": "healthy",
        "ai_provider": settings.ai_provider,
        "memori_enabled": memory_service.is_enabled()
    }
