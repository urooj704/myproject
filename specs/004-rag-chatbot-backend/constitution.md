# Constitution: RAG Chatbot Backend Architecture

**Version**: 1.0.0
**Created**: 2025-12-25
**Branch**: `004-rag-chatbot-backend`

## Preamble

This constitution establishes the foundational principles, architectural constraints, and operational requirements for the RAG (Retrieval-Augmented Generation) Chatbot Backend. The system is designed to provide intelligent question-answering capabilities over the Physical AI & Humanoid Robotics course documentation, with strict adherence to content-grounded responses.

## Core Principles

### I. Content Grounded Truth

All chatbot responses MUST be grounded exclusively in retrieved content from the indexed Docusaurus modules and chapters. The system shall not generate responses based on external knowledge, general knowledge, or unverified sources.

**Rationale**: Educational content requires accuracy. Students rely on the chatbot for correct information about robotics concepts. Hallucinations in educational contexts can propagate misconceptions and undermine learning.

### II. Retrieval-First Architecture

The system MUST perform retrieval operations BEFORE any generation. No LLM call shall proceed without confirmed retrieved content meeting minimum relevance thresholds.

**Rationale**: Retrieval-first ensures responses are anchored in source material. This prevents hallucinations and ensures answers can be traced to specific chapter content.

### III. Module Integrity

Each of the 4 course modules and their chapters must be preserved as distinct knowledge units with complete metadata. Content must not be commingled or decontextualized.

**Rationale**: Students need to know which module and chapter contains the relevant information. Cross-referencing and learning path navigation depend on clear module boundaries.

### IV. Secure Configuration

All secrets, API keys, and sensitive configuration MUST be managed through environment variables. No hardcoded credentials are permitted.

**Rationale**: Security is non-negotiable. Environment-based configuration enables safe development, deployment, and team collaboration without credential exposure.

## Architecture Rules

### Directory Structure

All backend code MUST reside within `/backend`:

```
/backend
├── .venv/                  # Python virtual environment
├── src/
│   ├── api/
│   │   └── routes/        # FastAPI route handlers
│   ├── services/          # Business logic
│   │   ├── rag_service.py # Retrieval and generation
│   │   ├── embedding.py   # OpenAI embeddings
│   │   └── qdrant.py      # Vector database operations
│   ├── models/            # Pydantic models
│   ├── db/                # Database operations
│   │   └── postgres.py    # Neon Postgres layer
│   ├── ingestion/         # Content ingestion
│   │   └── docusaurus.py  # Docusaurus parsing
│   └── utils/             # Helpers and utilities
├── data/                   # Local data storage
├── .env                    # Environment variables (gitignored)
├── .env.example            # Template for environment variables
├── requirements.txt        # Python dependencies
└── main.py                 # Application entry point
```

### Technology Stack Mandates

| Component | Technology | Justification |
|-----------|------------|---------------|
| API Framework | FastAPI | High-performance, native async, auto-docs |
| LLM | OpenAI GPT-4o | Best quality/price for RAG |
| Embeddings | OpenAI text-embedding-3-small | Cost-effective, 1536 dimensions |
| Vector DB | Qdrant Cloud (Free Tier) | Managed, excellent performance |
| Database | Neon Serverless Postgres | Serverless, good free tier |
| Language | Python 3.11+ | Ecosystem compatibility |

## Data Management

### Content Metadata Schema

Every ingested chapter MUST store:

```json
{
  "id": "uuid",
  "module_name": "Module 1: Python AI Integration with ROS 2",
  "module_slug": "module-01-python-ai-ros2",
  "chapter_name": "Introduction to ROS 2 and the Robotic Nervous System",
  "chapter_slug": "chapter-01-intro-ros2-nervous-system",
  "source_path": "docs/modules/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system.md",
  "content_hash": "sha256 of content",
  "created_at": "ISO timestamp",
  "updated_at": "ISO timestamp"
}
```

### Embedding Storage

- Vector collection: `book_chapters`
- Metadata stored alongside vectors in payload
- Cosine similarity for retrieval

## Retrieval Constraints

### Grounding Rules

1. **Minimum Relevance Threshold**: Query embedding cosine similarity must exceed 0.7
2. **Maximum Results**: Return top 5 most relevant chunks
3. **Context Window**: Use last 4096 tokens from retrieved content
4. **Empty Retrieval Handling**: Return fallback message requesting rephrasing

### Selection Mode

When user provides selected text:
- Use ONLY the selected text as query context
- Do NOT fall back to global book search
- Generate response using selected text + explicit instruction

### Prohibited Responses

The system MUST refuse to answer:
- Questions outside indexed content scope
- Requests for information beyond chapter content
- General knowledge questions not covered in modules

**Response Pattern**: "I don't have information about that in the course modules. You can ask me about ROS 2, robot kinematics, sensors, VLA systems, or other topics covered in the Physical AI & Humanoid Robotics course."

## API Specifications

### Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/health` | Backend health check |
| POST | `/ingest` | Ingest Docusaurus modules |
| POST | `/chat` | Global book RAG chat |
| POST | `/chat/selection` | Selection-constrained RAG |

### Response Formats

**Chat Response**:
```json
{
  "response": "Answer text...",
  "sources": [
    {
      "module": "Module 1",
      "chapter": "Chapter 1",
      "relevance_score": 0.85
    }
  ],
  "retrieved_chunks": 3
}
```

**Error Response**:
```json
{
  "error": "Human-readable error message",
  "code": "ERROR_CODE"
}
```

## Environment Configuration

### Required Variables

```bash
# OpenAI
OPENAI_API_KEY=sk-...

# Qdrant Cloud
QDRANT_URL=https://xyz-123.qdrant.cloud
QDRANT_API_KEY=...

# Neon Postgres
NEON_DATABASE_URL=postgres://user:pass@ep-xyz.us-east-1.aws.neon.tech/main
```

### Validation

Backend MUST fail fast if required keys are missing:

```python
def validate_env():
    required = ['OPENAI_API_KEY', 'QDRANT_URL', 'QDRANT_API_KEY', 'NEON_DATABASE_URL']
    for key in required:
        if not os.getenv(key):
            raise EnvironmentError(f"Missing required env var: {key}")
```

## Operational Requirements

### Startup Sequence

1. Load and validate environment variables
2. Connect to Qdrant Cloud
3. Connect to Neon Postgres
4. Verify OpenAI API access
5. Create indexes if missing
6. Log readiness status

### Logging Standards

- JSON format for production parsing
- Log levels: DEBUG, INFO, WARNING, ERROR
- Structured logs with request IDs
- Error traces for debugging

### CORS Configuration

Enable CORS for Docusaurus frontend:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Quality Standards

### Code Organization

- Single Responsibility Principle per module
- Clear separation: API routes → Services → Data layer
- No circular dependencies
- Type hints throughout

### Testing Requirements

- Unit tests for core logic
- Integration tests for API endpoints
- Test coverage target: 80%

### Documentation

- Docstrings for all public functions
- README with setup instructions
- API documentation via FastAPI auto-docs

## Success Criteria

1. **Content Coverage**: All 4 modules and 12 chapters successfully indexed
2. **Retrieval Accuracy**: Top-5 retrieval contains relevant information (measured by manual review)
3. **Response Grounding**: 100% of responses reference sources from indexed content
4. **Hallucination Prevention**: Zero ungrounded claims in responses
5. **Performance**: Chat response under 5 seconds
6. **Availability**: Backend starts without errors when env vars provided

## Governance

### Amendment Procedure

Constitutional changes require:
1. Documentation of rationale
2. Impact assessment on existing implementation
3. Review by at least one team member
4. Version bump following semantic versioning

### Compliance Verification

- All code must pass linting (flake8, black)
- No hardcoded secrets in any commit
- Dependencies reviewed for security

---

**This constitution is the authoritative source for all architectural decisions. Deviation requires explicit constitutional amendment.**
