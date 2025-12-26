---
id: "004"
title: "Create RAG chatbot backend plan"
stage: "plan"
date: "2025-12-25"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "004-rag-chatbot-backend"
branch: "004-rag-chatbot-backend"
user: "king"
command: "/sp.plan"
labels: ["rag","chatbot","backend","fastapi","plan"]
links:
  spec: "specs/004-rag-chatbot-backend/spec.md"
  plan: "specs/004-rag-chatbot-backend/plan.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/004-rag-chatbot-backend/plan.md"
  - "specs/004-rag-chatbot-backend/research.md"
  - "specs/004-rag-chatbot-backend/data-model.md"
  - "specs/004-rag-chatbot-backend/quickstart.md"
  - "specs/004-rag-chatbot-backend/contracts/openapi.yaml"
tests: []
---

## Prompt

/sp.plan

Objective:
Implement a secure, modular Retrieval-Augmented Generation (RAG) chatbot backend that integrates with an existing Docusaurus book containing 4 modules and their chapters.

Phase 1: Backend Foundation
- Create `/backend` directory
- Initialize Python virtual environment at `/backend/.venv`
- Install required dependencies
- Set up `.env.example` for all API keys and secrets
- Configure environment variable loading

Phase 2: FastAPI Application Setup
- Initialize FastAPI app
- Configure CORS for Docusaurus frontend
- Add health check endpoint (`/health`)
- Set up structured logging and error handling

Phase 3: Data Ingestion Pipeline
- Locate Docusaurus book content (modules and chapters)
- Parse markdown files for all 4 modules
- Clean and normalize text content
- Attach metadata (module name, chapter name, source path)
- Generate embeddings
- Store embeddings in Qdrant Cloud
- Store metadata in Neon Serverless Postgres
- Expose ingestion endpoint (`/ingest`)

Phase 4: Vector Retrieval Layer
- Implement semantic search over Qdrant
- Retrieve top relevant chunks with metadata
- Enforce retrieval-only context for generation
- Handle empty or low-confidence retrieval cases safely

Phase 5: RAG Chat Logic
- Implement `/chat` endpoint for global book mode
- Retrieve context from all modules and chapters
- Generate grounded responses using OpenAI Agents / ChatKit SDKs

Phase 6: Selected-Text Chat Mode
- Implement `/chat/selection` endpoint
- Accept user-selected text payload
- Disable global retrieval
- Generate answers using only provided text

Phase 7: Security & Configuration
- Ensure API-key-driven startup
- Validate missing or inval

## Response snapshot

Created comprehensive implementation plan with Phase 0 research and Phase 1 design artifacts:

**Plan Document (plan.md)**:
- Technical context: Python 3.11+, FastAPI, OpenAI, Qdrant Cloud, Neon Postgres
- Constitution check: All 5 principles passed (Content Grounded Truth, Retrieval-First, Module Integrity, Secure Configuration, Reproducible Maintainability)
- Full source code structure following constitution mandates

**Research Findings (research.md)**:
- Technology decisions with rationale and alternatives considered
- LLM: OpenAI GPT-4o (quality/price ratio)
- Embeddings: text-embedding-3-small (1536 dimensions, cost-effective)
- Vector DB: Qdrant Cloud Free Tier
- Metadata: Neon Serverless Postgres
- API Framework: FastAPI with Pydantic v2

**Data Model (data-model.md)**:
- 4 core entities: ChapterChunk, VectorEmbedding, IngestionJob, ChatSession
- API request/response models (ChatRequest, ChatResponse, HealthResponse, etc.)
- PostgreSQL schema with indexes
- Qdrant collection configuration

**API Contracts (contracts/openapi.yaml)**:
- OpenAPI 3.1.0 specification
- 4 endpoints: GET /health, POST /ingest, POST /chat, POST /chat/selection
- Full request/response schemas with validation rules

**Quickstart Guide (quickstart.md)**:
- Setup instructions for all platforms
- Environment configuration
- Running the backend (dev and production modes)
- Testing and troubleshooting

## Outcome

- ✅ Impact: Implementation plan completed for RAG chatbot backend with 7 phases
- 🧪 Tests: No tests executed
- 📁 Files: 5 new files created (plan.md, research.md, data-model.md, quickstart.md, openapi.yaml)
- 🔁 Next prompts: `/sp.tasks` to generate testable implementation tasks
- 🧠 Reflection: Constitution already defined technology stack. All decisions aligned with constitutional principles. No clarifications needed.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All constitutional gates passed
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
