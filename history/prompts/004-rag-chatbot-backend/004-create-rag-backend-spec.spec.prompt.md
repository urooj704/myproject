---
id: "004"
title: "Create RAG chatbot backend spec"
stage: "spec"
date: "2025-12-25"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "004-rag-chatbot-backend"
branch: "004-rag-chatbot-backend"
user: "king"
command: "/sp.specify"
labels: ["rag","chatbot","backend","fastapi","specification"]
links:
  spec: "specs/004-rag-chatbot-backend/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/004-rag-chatbot-backend/spec.md"
  - "specs/004-rag-chatbot-backend/constitution.md"
  - "specs/004-rag-chatbot-backend/checklists/requirements.md"
  - "history/prompts/004-rag-chatbot-backend/004-create-rag-backend-spec.spec.prompt.md"
tests: []
---

## Prompt

/sp.specify

Feature Name:
RAG Chatbot Backend for Docusaurus Book

Feature Description:
Build a backend system for a Retrieval-Augmented Generation (RAG) chatbot that integrates with an existing Docusaurus-based book. The chatbot must answer user questions strictly using content from the book, which consists of 4 modules and their chapters.

Scope:
- Backend-only implementation
- Frontend (Docusaurus chatbot UI) already exists
- All backend work must reside in a dedicated `/backend` directory

Backend Requirements:
- Use Python with FastAPI
- Create a Python virtual environment at `/backend/.venv`
- Backend must start functioning only after API keys are provided
- All secrets must be loaded via environment variables

Technology Stack:
- FastAPI for API layer
- OpenAI Agents / ChatKit SDKs for LLM interaction
- Qdrant Cloud (Free Tier) for vector storage
- Neon Serverless Postgres for metadata storage
- Python for all backend logic

Data Source:
- Use existing Docusaurus book content
- Ingest exactly 4 modules and their chapters
- Extract text from module and chapter files
- Store embeddings with metadata (module name, chapter name, source path)

RAG Behavior:
- All chatbot answers must be grounded in retrieved book content
- No responses outside indexed modules and chapters
- Retrieval must occur before generation
- Reject or safely respond when no relevant content is found

Chat Modes:
1. Global Book Mode:
   - Answer questions using all modules and chapters

2. Selected-Text Mode:
   - Accept user-selected text from frontend
   - Generate answers using ONLY the provided text
   - Do not retrieve from the full book in this mode

API Endpoints:
- GET `/health`
- POST `/ingest`
- POST `/chat`
- POST `/chat/selection`

Operational Requirements:
- Single-command startup after setup
- CORS

## Response snapshot

Created comprehensive feature specification for RAG chatbot backend based on existing constitution. Filled in all mandatory sections:
- User Scenarios & Testing: 4 prioritized user stories (Query Course Content P1, Ingest Content P1, Selection-Constrained Querying P2, Health Monitoring P2) with acceptance scenarios
- Functional Requirements: 15 FRs covering all endpoints, retrieval constraints, and system behaviors
- Key Entities: Chapter Chunk, Vector Embedding, Chat Session, Ingestion Job
- Success Criteria: 10 measurable, technology-agnostic outcomes
- Assumptions and Dependencies documented

Created specification quality checklist with 37 validation items, all passing.

## Outcome

- ✅ Impact: Feature specification completed for RAG chatbot backend with 4 user stories, 15 functional requirements, 10 success criteria
- 🧪 Tests: No tests executed
- 📁 Files: 4 files created/modified (spec.md, constitution.md, checklist, PHR)
- 🔁 Next prompts: `/sp.clarify` (optional) or `/sp.plan` to create implementation architecture
- 🧠 Reflection: No clarifications needed - user description was clear and aligned with existing constitution. All decisions made with reasonable defaults based on industry standards for RAG systems.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All 37 checklist items passed
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
