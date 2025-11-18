"""Pydantic models for request/response schemas"""

from pydantic import BaseModel, Field
from typing import Optional, List


class ChatMessage(BaseModel):
    """Single chat message"""
    role: str = Field(..., description="Role of the message sender (user/assistant)")
    content: str = Field(..., description="Content of the message")


class ChatRequest(BaseModel):
    """Chat request payload"""
    message: str = Field(..., description="User message", min_length=1)
    user_id: str = Field(default="default_user", description="User ID for memory isolation")
    session_id: Optional[str] = Field(None, description="Session ID for conversation tracking")
    max_tokens: int = Field(default=1024, ge=1, le=4096, description="Maximum tokens in response")
    temperature: float = Field(default=1.0, ge=0.0, le=1.0, description="Sampling temperature")


class ChatResponse(BaseModel):
    """Chat response payload"""
    response: str = Field(..., description="AI assistant response")
    user_id: str = Field(..., description="User ID")
    session_id: str = Field(..., description="Session ID")
    model: str = Field(..., description="Model used for generation")
    tokens_used: Optional[int] = Field(None, description="Total tokens used")


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    memori_enabled: bool
