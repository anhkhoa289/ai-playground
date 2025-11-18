# AI Playground 🤖

A modern conversational AI API built with **FastAPI**, supporting both **Anthropic Claude** and **Google Gemini**, with persistent memory powered by **Memori**.

## Features

- **Multiple AI Providers**: Choose between Claude or Gemini via environment configuration
- **Persistent Memory**: Conversations are remembered across sessions using Memori
- **Flexible Database**: Support for SQLite, PostgreSQL, MySQL, Neon, and Supabase
- **RESTful API**: Clean and documented API endpoints with FastAPI
- **User Isolation**: Multi-user support with memory isolation per user/session
- **Easy Configuration**: All settings via environment variables

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **Anthropic Claude**: Advanced AI assistant (Claude 3.5 Sonnet)
- **Google Gemini**: Google's latest AI model (Gemini 2.0)
- **Memori**: Open-source memory engine for persistent LLM context
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation using Python type annotations

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ai-playground
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy `.env.example` to `.env` and configure your settings:

```bash
cp .env.example .env
```

Edit `.env` with your API keys:

```bash
# Choose AI provider: 'claude' or 'gemini'
AI_PROVIDER=claude

# For Claude
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# For Gemini
GEMINI_API_KEY=your_gemini_api_key_here

# Database (default: SQLite)
MEMORI_DB_URL=sqlite:///./memori.db
```

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:

- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

## API Endpoints

### Health Check

```bash
GET /
GET /health
```

Response:
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "memori_enabled": true
}
```

### Chat

```bash
POST /chat/
```

Request:
```json
{
  "message": "Hello! How are you?",
  "user_id": "user123",
  "session_id": "optional-session-id",
  "max_tokens": 1024,
  "temperature": 1.0
}
```

Response:
```json
{
  "response": "Hello! I'm doing well, thank you...",
  "user_id": "user123",
  "session_id": "abc-123-def",
  "model": "claude-3-5-sonnet-20241022",
  "tokens_used": 150
}
```

### Chat Health

```bash
GET /chat/health
```

Response:
```json
{
  "status": "healthy",
  "ai_provider": "claude",
  "memori_enabled": true
}
```

## Configuration

### AI Provider

Choose your AI provider by setting `AI_PROVIDER` in `.env`:

```bash
# Use Anthropic Claude
AI_PROVIDER=claude
ANTHROPIC_API_KEY=sk-ant-xxx

# OR use Google Gemini
AI_PROVIDER=gemini
GEMINI_API_KEY=xxx
```

### Database Configuration

Memori supports multiple databases. Configure via `MEMORI_DB_URL`:

**SQLite (Default - Development)**
```bash
MEMORI_DB_URL=sqlite:///./memori.db
```

**PostgreSQL (Production)**
```bash
MEMORI_DB_URL=postgresql://username:password@localhost:5432/memori_db
```

**Neon (Serverless Postgres)**
```bash
MEMORI_DB_URL=postgresql://user:password@ep-xxx.region.aws.neon.tech/memori?sslmode=require
```

**Supabase**
```bash
MEMORI_DB_URL=postgresql://postgres:password@db.xxx.supabase.co:5432/postgres
```

**MySQL**
```bash
MEMORI_DB_URL=mysql://username:password@localhost:3306/memori_db
```

## Project Structure

```
ai-playground/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── models.py            # Pydantic models
│   ├── routers/
│   │   ├── __init__.py
│   │   └── chat.py          # Chat endpoints
│   └── services/
│       ├── __init__.py
│       ├── ai_service.py    # AI provider abstraction
│       ├── claude_service.py # Anthropic Claude integration
│       ├── gemini_service.py # Google Gemini integration
│       └── memory_service.py # Memori integration
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How It Works

### Persistent Memory with Memori

Memori automatically intercepts LLM API calls and:

1. **Pre-Call**: Retrieves relevant memories and injects context into messages
2. **Post-Call**: Extracts entities, categorizes information, and stores conversations
3. **Background**: Analyzes patterns and promotes essential memories

This means your AI assistant remembers previous conversations and can reference them naturally!

### Multi-User Support

Each user gets isolated memory:

```python
# User 1's conversation
POST /chat/ {"message": "My name is Alice", "user_id": "user1"}

# User 2's conversation (separate memory)
POST /chat/ {"message": "My name is Bob", "user_id": "user2"}

# Later...
POST /chat/ {"message": "What's my name?", "user_id": "user1"}
# Response: "Your name is Alice"
```

## Development

### Install Dev Dependencies

```bash
pip install -r requirements.txt
```

### Run with Auto-Reload

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Environment Variables

See `.env.example` for all available configuration options.

## API Keys

### Anthropic Claude

Get your API key from: https://console.anthropic.com/

### Google Gemini

Get your API key from: https://ai.google.dev/

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## About

This project demonstrates the integration of:

- Modern FastAPI web framework
- Multiple AI providers (Claude & Gemini)
- Persistent memory with Memori
- Clean architecture and configuration management

Built with love for the AI community! 🚀
