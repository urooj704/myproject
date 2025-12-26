# Data Model: RAG Chatbot Backend

**Feature**: RAG Chatbot Backend for Docusaurus Book
**Date**: 2025-12-25
**Related**: [spec.md](./spec.md), [plan.md](./plan.md)

## Entities

### ChapterChunk

Represents an atomic unit of content extracted from a Docusaurus chapter.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier for the chunk |
| `module_name` | String (255) | Yes | Human-readable module title |
| `module_slug` | String (100) | Yes | URL-safe module identifier |
| `chapter_name` | String (255) | Yes | Human-readable chapter title |
| `chapter_slug` | String (100) | Yes | URL-safe chapter identifier |
| `source_path` | String (500) | Yes | Relative path to source markdown file |
| `content_hash` | SHA-256 | Yes | Hash of chunk content for deduplication |
| `content_text` | Text | Yes | Actual text content of the chunk |
| `chunk_index` | Integer | Yes | Position of chunk within chapter |
| `created_at` | ISO-8601 | Yes | Timestamp of ingestion |
| `updated_at` | ISO-8601 | Yes | Timestamp of last update |

**Relationships**:
- One-to-Many with `VectorEmbedding` (one chunk has one embedding)
- Many-to-One with `Module` (via module_slug)

### VectorEmbedding

Stores the vector representation of a ChapterChunk for similarity search.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `chunk_id` | UUID (FK) | Yes | Reference to ChapterChunk |
| `embedding` | Array(1536) | Yes | OpenAI text-embedding-3-small output |
| `dimensions` | Integer | Yes | Always 1536 for consistency check |
| `model` | String | Yes | "text-embedding-3-small" |
| `created_at` | ISO-8601 | Yes | Timestamp of embedding creation |

**Indexes**:
- HNSW index on `embedding` for cosine similarity search

### IngestionJob

Tracks content ingestion runs for monitoring and debugging.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `status` | Enum | Yes | "started", "in_progress", "completed", "failed" |
| `files_processed` | Integer | Yes | Count of markdown files processed |
| `chunks_created` | Integer | Yes | Count of chunks successfully created |
| `embeddings_created` | Integer | Yes | Count of embeddings successfully generated |
| `errors` | JSON | No | Array of error objects with file and message |
| `started_at` | ISO-8601 | Yes | Job start timestamp |
| `completed_at` | ISO-8601 | No | Job completion timestamp |

### ChatSession

Records chat interactions for debugging and improvement.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `query` | Text | Yes | User's original question |
| `response` | Text | Yes | Generated response |
| `mode` | Enum | Yes | "global" or "selection" |
| `retrieved_chunks` | Integer | Yes | Number of chunks used for context |
| `sources` | JSON | Yes | Array of source citations |
| `latency_ms` | Integer | Yes | Processing time in milliseconds |
| `created_at` | ISO-8601 | Yes | Session timestamp |

## API Request/Response Models

### ChatRequest (Global Mode)

```json
{
  "query": "What is ROS 2?",
  "max_chunks": 5
}
```

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| `query` | String | Yes | Min 3 chars, max 2000 chars |
| `max_chunks` | Integer | No | Min 1, Max 10, Default 5 |

### SelectionChatRequest (Selection Mode)

```json
{
  "selection": "ROS 2 is the Robot Operating System version 2...",
  "query": "Explain this in simpler terms"
}
```

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| `selection` | String | Yes | Min 10 chars, max 8000 chars |
| `query` | String | Yes | Min 3 chars, max 2000 chars |

### ChatResponse

```json
{
  "response": "ROS 2 is the second generation...",
  "sources": [
    {
      "module": "Module 1: Python AI Integration with ROS 2",
      "chapter": "Introduction to ROS 2",
      "relevance_score": 0.85
    }
  ],
  "retrieved_chunks": 3
}
```

| Field | Type | Description |
|-------|------|-------------|
| `response` | String | Generated answer |
| `sources` | Array[Source] | Citation information |
| `retrieved_chunks` | Integer | Count of chunks used |

### HealthResponse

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

## Database Schema (PostgreSQL)

```sql
-- ChapterChunks table
CREATE TABLE chapter_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    module_name VARCHAR(255) NOT NULL,
    module_slug VARCHAR(100) NOT NULL,
    chapter_name VARCHAR(255) NOT NULL,
    chapter_slug VARCHAR(100) NOT NULL,
    source_path VARCHAR(500) NOT NULL,
    content_hash VARCHAR(64) NOT NULL,
    content_text TEXT NOT NULL,
    chunk_index INTEGER NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(content_hash, chunk_index)
);

-- IngestionJobs table
CREATE TABLE ingestion_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    status VARCHAR(20) NOT NULL CHECK (status IN ('started', 'in_progress', 'completed', 'failed')),
    files_processed INTEGER DEFAULT 0,
    chunks_created INTEGER DEFAULT 0,
    embeddings_created INTEGER DEFAULT 0,
    errors JSONB DEFAULT '[]'::jsonb,
    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE
);

-- ChatSessions table
CREATE TABLE chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    query TEXT NOT NULL,
    response TEXT NOT NULL,
    mode VARCHAR(20) NOT NULL CHECK (mode IN ('global', 'selection')),
    retrieved_chunks INTEGER NOT NULL,
    sources JSONB NOT NULL,
    latency_ms INTEGER NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_chunks_module_slug ON chapter_chunks(module_slug);
CREATE INDEX idx_chunks_chapter_slug ON chapter_chunks(chapter_slug);
CREATE INDEX idx_chunks_source_path ON chapter_chunks(source_path);
CREATE INDEX idx_sessions_created_at ON chat_sessions(created_at);
```

## Vector Collection (Qdrant)

```json
{
  "collection_name": "book_chapters",
  "vectors": {
    "size": 1536,
    "distance": "Cosine"
  },
  "payload_schema": {
    "module_name": "keyword",
    "module_slug": "keyword",
    "chapter_name": "keyword",
    "chapter_slug": "keyword",
    "source_path": "text",
    "content_hash": "keyword"
  }
}
```
