# Implementation Plan: RAG Chatbot Backend

**Branch**: `004-rag-chatbot-backend` | **Date**: 2025-12-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification for RAG chatbot backend integrating with Docusaurus book

## Summary

Implement a secure, modular Retrieval-Augmented Generation (RAG) chatbot backend that enables students to query the Physical AI & Humanoid Robotics course documentation. The system will parse Docusaurus markdown files from 4 modules, generate embeddings using OpenAI's embedding model, store vectors in Qdrant Cloud, and generate responses grounded exclusively in retrieved content.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: FastAPI, OpenAI SDK, Qdrant client, asyncpg (Neon Postgres)
**Storage**: Qdrant Cloud (vector storage), Neon Serverless Postgres (metadata)
**Testing**: pytest with async support
**Target Platform**: Linux server (Vercel Serverless Functions compatible)
**Project Type**: Single backend project
**Performance Goals**: Chat response under 5 seconds (SC-002)
**Constraints**: API-key-driven startup, environment-only secrets, retrieval-first architecture
**Scale/Scope**: 4 modules with chapters, ~12 chapters total

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Constitutional Principle | Compliance Status | Notes |
|--------------------------|-------------------|-------|
| I. Content Grounded Truth | ✅ PASS | Retrieval-first architecture enforced; no external knowledge |
| II. Retrieval-First Architecture | ✅ PASS | Minimum relevance threshold 0.7; retrieval before generation |
| III. Module Integrity | ✅ PASS | Metadata preserved per chunk (module_name, chapter_name, source_path) |
| IV. Secure Configuration | ✅ PASS | All secrets via environment variables; fail-fast validation |
| V. Reproducible Maintainability | ✅ PASS | Deterministic builds; version-controlled configurations |

## Project Structure

### Documentation (this feature)

```text
specs/004-rag-chatbot-backend/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── openapi.yaml     # OpenAPI 3.0 specification
├── spec.md              # Feature specification
├── constitution.md      # Architectural constraints
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
backend/
├── .venv/                       # Python virtual environment
├── src/
│   ├── __init__.py
│   ├── main.py                  # FastAPI application entry point
│   ├── config.py                # Environment variable loading and validation
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── health.py        # GET /health endpoint
│   │   │   ├── ingest.py        # POST /ingest endpoint
│   │   │   ├── chat.py          # POST /chat endpoint
│   │   │   └── selection.py     # POST /chat/selection endpoint
│   │   └── dependencies.py      # Route dependencies (auth, services)
│   ├── services/
│   │   ├── __init__.py
│   │   ├── rag_service.py       # Core RAG logic (retrieval + generation)
│   │   ├── embedding.py         # OpenAI embedding service
│   │   ├── qdrant.py            # Qdrant vector database operations
│   │   └── llm.py               # OpenAI chat completion service
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py           # Pydantic request/response models
│   │   └── entities.py          # Domain entities (ChapterChunk, etc.)
│   ├── db/
│   │   ├── __init__.py
│   │   ├── postgres.py          # Neon Postgres operations
│   │   └── migrations/          # Schema migrations
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── parser.py            # Markdown parsing and cleaning
│   │   ├── docusaurus.py        # Docusaurus directory traversal
│   │   └── chunking.py          # Text chunking strategies
│   └── utils/
│       ├── __init__.py
│       ├── logging.py           # Structured JSON logging setup
│       ├── errors.py            # Custom exception handling
│       └── metrics.py           # Request timing and metrics
├── data/                         # Local data storage (cache, temp files)
├── .env                          # Environment variables (gitignored)
├── .env.example                  # Template for environment variables
├── requirements.txt              # Python dependencies
├── pyproject.toml                # Python project configuration
├── tests/
│   ├── __init__.py
│   ├── conftest.py               # Pytest configuration
│   ├── unit/
│   │   ├── test_parser.py
│   │   ├── test_models.py
│   │   └── test_services.py
│   └── integration/
│       ├── test_api.py
│       └── test_rag_flow.py
├── Dockerfile                    # Container deployment (optional)
└── README.md                     # Documentation
```

**Structure Decision**: Backend-only implementation following the constitution's mandated directory structure. Clear separation of concerns: API routes → Services → Data layer.

## Complexity Tracking

> Not applicable - no constitutional violations requiring justification.

## Phase 0: Research

The constitution already defines the technology stack and architectural decisions. Key findings consolidated in [research.md](./research.md):

- OpenAI GPT-4o selected for generation quality/price ratio
- OpenAI text-embedding-3-small for cost-effective embeddings (1536 dimensions)
- Qdrant Cloud Free Tier for managed vector storage
- Neon Serverless Postgres for serverless metadata persistence

## Phase 1: Design Artifacts

Generated artifacts documenting the implementation design:

- [data-model.md](./data-model.md) - Entity definitions and data structures
- [quickstart.md](./quickstart.md) - Setup and running instructions
- [contracts/openapi.yaml](./contracts/openapi.yaml) - OpenAPI 3.0 specification

## Next Steps

Run `/sp.tasks` to generate the testable implementation tasks from this plan.
