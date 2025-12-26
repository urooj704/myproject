# Research Findings: RAG Chatbot Backend

**Feature**: RAG Chatbot Backend for Docusaurus Book
**Date**: 2025-12-25
**Source**: Feature specification and existing constitution

## Technology Decisions

### LLM Provider: OpenAI GPT-4o

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Model | GPT-4o | Best quality-to-price ratio for RAG workloads |
| API | Chat Completions | Native streaming support, function calling ready |
| Context Window | 128K tokens | Sufficient for retrieved content + query |

**Alternatives Considered**:
- GPT-4o-mini: Lower cost but degraded reasoning for technical content
- Claude 3.5 Sonnet: Excellent reasoning but higher cost per token
- Local models (Llama 3): Requires GPU infrastructure, not feasible for this scope

### Embedding Model: OpenAI text-embedding-3-small

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Model | text-embedding-3-small | Cost-effective, 1536 dimensions |
| Dimensions | 1536 | Good balance of semantic capture vs storage |
| Usage | Query encoding + chunk encoding | Consistent embedding space |

**Alternatives Considered**:
- text-embedding-3-large: Higher quality but 4x cost, diminishing returns for this use case
- text-embedding-ada-002: Legacy model, being phased out

### Vector Database: Qdrant Cloud (Free Tier)

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Provider | Qdrant Cloud | Managed service, excellent free tier |
| Collection | book_chapters | Single collection for all content |
| Similarity | Cosine | Standard for embedding similarity |
| Max Results | 5 | Per constitution requirement |

**Alternatives Considered**:
- Pinecone: Excellent but no free tier for production use
- Weaviate: Self-hosted requires infrastructure management
- Chroma: Local-first but lacks managed cloud offering

### Metadata Storage: Neon Serverless Postgres

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Provider | Neon Serverless Postgres | Serverless, generous free tier |
| Schema | Normalized with content_hash | Enables deduplication |
| Access | asyncpg (async driver) | Native async support in Python |

**Alternatives Considered**:
- Supabase: Good but more focused on full auth + storage
- PlanetScale: MySQL-based, less familiar to team
- Local SQLite: Not suitable for production deployment

### API Framework: FastAPI

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Framework | FastAPI | Native async, auto OpenAPI docs, type validation |
| ASGI Server | Uvicorn | Recommended production server |
| Validation | Pydantic v2 | Native integration, strict typing |

**Alternatives Considered**:
- Flask: No native async, requires extensions for modern patterns
- Django: Overkill for single-service application
- aiohttp: Lower-level, more boilerplate required

## Integration Patterns

### RAG Pipeline Architecture

```
User Query → Embed → Qdrant Search → Top 5 Chunks → Prompt Template → OpenAI → Response
                   ↓
              Metadata Filter (module, chapter)
```

### Chunking Strategy

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Chunk Size | ~1000 tokens | Balance context vs granularity |
| Overlap | ~100 tokens | Prevent context fragmentation |
| Separator | Sentence boundaries | Preserve semantic coherence |

### Prompt Engineering

**System Prompt (Global Mode)**:
```
You are a helpful tutor for the Physical AI & Humanoid Robotics course.
Answer questions based ONLY on the provided context from the course modules.
If the answer is not in the context, say so clearly.
Cite your sources using the format: [Module X, Chapter Y]
```

**System Prompt (Selection Mode)**:
```
You are a helpful tutor for the Physical AI & Humanoid Robotics course.
Answer the user's question based ONLY on the selected text provided.
Do not use any external knowledge.
```

## Security Considerations

### Environment Variable Validation

```python
REQUIRED_ENV_VARS = [
    "OPENAI_API_KEY",
    "QDRANT_URL",
    "QDRANT_API_KEY",
    "NEON_DATABASE_URL"
]

def validate_environment():
    missing = [v for v in REQUIRED_ENV_VARS if not os.getenv(v)]
    if missing:
        raise EnvironmentError(f"Missing required env vars: {missing}")
```

### API Key Handling

- Keys never logged or exposed in error messages
- API keys transmitted via HTTPS only
- No hardcoded fallbacks or defaults

## Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| Chat Response Time | < 5 seconds | Server-side processing |
| Ingestion Time | < 60 seconds | Full 4-module content |
| Startup Time | < 10 seconds | Time to healthy status |
| Memory Usage | < 500MB | Baseline container limit |

## Error Handling Patterns

### Retrieval Failures

- Empty results: Return fallback message requesting rephrase
- Low confidence (< 0.7 similarity): Treat as empty retrieval
- Rate limits: Return 429 with retry-after guidance

### Service Unavailability

- Qdrant down: Mark unhealthy, reject chat requests
- Neon down: Mark unhealthy, allow read-only operations
- OpenAI down: Return 503 Service Unavailable

## References

- [OpenAI Chat Completions API](https://platform.openai.com/docs/api-reference/chat)
- [OpenAI Embeddings API](https://platform.openai.com/docs/api-reference/embeddings)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Neon Serverless Postgres](https://neon.tech/docs/serverless/serverless-driver)
