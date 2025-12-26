# Quickstart: RAG Chatbot Backend

**Feature**: RAG Chatbot Backend for Docusaurus Book
**Date**: 2025-12-25

This guide covers setting up and running the RAG Chatbot Backend.

## Prerequisites

- Python 3.11 or higher
- pip or poetry for dependency management
- Git for version control

## Setup

### 1. Clone and Navigate

```bash
cd path/to/book
```

### 2. Create Virtual Environment

```bash
cd backend
python -m venv .venv
```

**Activate on Linux/macOS**:
```bash
source .venv/bin/activate
```

**Activate on Windows**:
```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or with poetry:
```bash
poetry install
```

### 4. Configure Environment Variables

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```bash
# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key

# Qdrant Cloud Configuration
QDRANT_URL=https://your-collection.qdrant.cloud
QDRANT_API_KEY=your-qdrant-api-key

# Neon Serverless Postgres Configuration
NEON_DATABASE_URL=postgres://user:pass@ep-xyz.us-east-1.aws.neon.tech/main
```

### 5. Verify Configuration

The backend will fail fast on startup if required variables are missing:

```bash
python -c "from src.config import validate_env; validate_env()"
```

If all variables are set, you'll see no output. If any are missing, you'll see an error.

## Running the Backend

### Development Mode

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The `--reload` flag enables auto-reload on code changes.

### Production Mode

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker (Optional)

```bash
docker build -t rag-chatbot-backend .
docker run -p 8000:8000 --env-file .env rag-chatbot-backend
```

## Verifying the Deployment

### Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "services": {
    "qdrant": {"status": "connected", "latency_ms": 45},
    "neon": {"status": "connected", "latency_ms": 23},
    "openai": {"status": "connected", "latency_ms": 120}
  },
  "version": "1.0.0",
  "uptime_seconds": 3600
}
```

### Ingest Content

```bash
curl -X POST http://localhost:8000/ingest
```

Expected response:
```json
{
  "status": "completed",
  "files_processed": 12,
  "chunks_created": 48,
  "embeddings_created": 48,
  "duration_seconds": 45.5,
  "errors": []
}
```

### Test Chat (Global Mode)

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "What is ROS 2?"}'
```

Expected response:
```json
{
  "response": "ROS 2 (Robot Operating System 2) is the second generation...",
  "sources": [
    {
      "module": "Module 1: Python AI Integration with ROS 2",
      "chapter": "Introduction to ROS 2 and the Robotic Nervous System",
      "relevance_score": 0.85
    }
  ],
  "retrieved_chunks": 3
}
```

### Test Chat (Selection Mode)

```bash
curl -X POST http://localhost:8000/chat/selection \
  -H "Content-Type: application/json" \
  -d '{
    "selection": "ROS 2 is the Robot Operating System version 2, designed for production systems.",
    "query": "Summarize this"
  }'
```

## API Documentation

FastAPI provides interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Unit Tests Only

```bash
pytest tests/unit/ -v
```

### Run Integration Tests Only

```bash
pytest tests/integration/ -v
```

### Test Coverage

```bash
pytest --cov=src tests/
```

## Project Structure

```
backend/
├── src/
│   ├── main.py              # Application entry point
│   ├── config.py            # Environment configuration
│   ├── api/
│   │   └── routes/          # API endpoints
│   ├── services/            # Business logic
│   ├── models/              # Pydantic schemas
│   ├── db/                  # Database operations
│   ├── ingestion/           # Content processing
│   └── utils/               # Utilities
├── tests/
│   ├── unit/                # Unit tests
│   └── integration/         # Integration tests
├── .env.example             # Environment template
├── requirements.txt         # Dependencies
└── README.md               # This file
```

## Troubleshooting

### "Missing required env var" Error

Ensure all required variables are set in your `.env` file:
- `OPENAI_API_KEY`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `NEON_DATABASE_URL`

### Connection Refused (Port 8000)

Check if another process is using port 8000:
```bash
# Linux/macOS
lsof -i :8000

# Windows
netstat -ano | findstr :8000
```

### Qdrant Connection Failed

Verify your Qdrant Cloud URL and API key. Ensure your IP is allowlisted in Qdrant Cloud settings.

### Neon Postgres Connection Failed

Verify your `NEON_DATABASE_URL` format:
```
postgres://[user]:[password]@[host]/[database]?sslmode=require
```

## Next Steps

1. Run `/sp.tasks` to generate implementation tasks
2. Implement the backend following the task list
3. Run tests to verify implementation
4. Deploy to production environment
