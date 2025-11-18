"""Main FastAPI application"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import chat
from app.models import HealthResponse
from app.services.memory_service import memory_service

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI Chatbot API with FastAPI, Claude/Gemini AI, and Memori for persistent memory",
    debug=settings.debug
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router)


@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint - Health check"""
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        memori_enabled=memory_service.is_enabled()
    )


@app.get("/health", response_model=HealthResponse)
async def health():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        memori_enabled=memory_service.is_enabled()
    )


@app.on_event("startup")
async def startup_event():
    """Startup event handler"""
    print(f"🚀 {settings.app_name} v{settings.app_version} starting...")
    print(f"📊 Memori: {'Enabled' if memory_service.is_enabled() else 'Disabled'}")
    print(f"🤖 AI Provider: {settings.ai_provider.upper()}")
    if settings.ai_provider == "claude":
        print(f"   Model: {settings.anthropic_model}")
    elif settings.ai_provider == "gemini":
        print(f"   Model: {settings.gemini_model}")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler"""
    print(f"👋 {settings.app_name} shutting down...")
