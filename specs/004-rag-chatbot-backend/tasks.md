# Tasks: RAG Chatbot Backend

**Input**: Design documents from `/specs/004-rag-chatbot-backend/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Backend Foundation

**Purpose**: Project initialization and basic structure

- [x] T001 [P] Create `/backend` directory structure per plan.md (src/, tests/, data/)
- [x] T002 Initialize Python 3.11+ project with pyproject.toml
- [x] T003 [P] Create requirements.txt with FastAPI, OpenAI, Qdrant, asyncpg dependencies
- [x] T004 Create and configure Python virtual environment at `/backend/.venv`
- [x] T005 Create `.env.example` template with all required API keys (OPENAI_API_KEY, QDRANT_URL, QDRANT_API_KEY, NEON_DATABASE_URL)
- [x] T006 [P] Configure linting (flake8, black) and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T007 Create `src/config.py` with environment variable loading and validation
- [x] T008 [P] Implement fail-fast validation for required env vars in config.py
- [x] T009 [P] Create `src/utils/logging.py` with structured JSON logging setup
- [x] T010 [P] Create `src/utils/errors.py` with custom exception handling
- [x] T011 [P] Create `src/utils/metrics.py` with request timing utilities
- [x] T012 Create `src/models/schemas.py` with Pydantic request/response models (ChatRequest, ChatResponse, HealthResponse, etc.)
- [x] T013 [P] Create `src/models/entities.py` with domain entities (ChapterChunk, IngestionJob, ChatSession)
- [x] T014 Setup database schema and migrations framework in `src/db/postgres.py`
- [x] T015 Create API routing and middleware structure in `src/api/routes/__init__.py`
- [x] T016 Configure CORS middleware for Docusaurus frontend origins

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Query Course Content (Priority: P1) MVP

**Goal**: Students can ask questions about indexed book content and receive grounded responses

**Independent Test**: POST /chat with a query about indexed content returns a response with source citations

### Tests for User Story 1

> NOTE: Write these tests FIRST, ensure they FAIL before implementation

- [ ] T017 [P] [US1] Unit test for embedding service in tests/unit/test_embedding.py
- [ ] T018 [P] [US1] Unit test for LLM service in tests/unit/test_llm.py
- [ ] T019 [US1] Contract test for POST /chat endpoint in tests/integration/test_chat_api.py
- [ ] T020 [P] [US1] Integration test for RAG flow in tests/integration/test_rag_flow.py

### Implementation for User Story 1

- [x] T021 [P] [US1] Create `src/services/embedding.py` for OpenAI text-embedding-3-small
- [x] T022 [P] [US1] Create `src/services/llm.py` for OpenAI GPT-4o chat completions
- [x] T023 [US1] Create `src/services/qdrant.py` for Qdrant Cloud vector operations
- [x] T024 [US1] Create `src/services/rag_service.py` with retrieval-first logic
- [x] T025 [US1] Implement minimum relevance threshold (0.7) filtering
- [x] T026 [US1] Implement prompt template for global book mode
- [x] T027 [US1] Create source citation generation with module/chapter/relevance_score
- [x] T028 [US1] Implement POST /chat endpoint in `src/api/routes/chat.py`

**Checkpoint**: User Story 1 complete - chat functionality works with source citations

---

## Phase 4: User Story 2 - Content Ingestion (Priority: P1)

**Goal**: Administrators can ingest Docusaurus documentation into the system

**Independent Test**: POST /ingest successfully processes all 4 modules and creates embeddings

### Tests for User Story 2

- [ ] T029 [P] [US2] Unit test for markdown parser in tests/unit/test_parser.py
- [ ] T030 [P] [US2] Unit test for chunking logic in tests/unit/test_chunking.py
- [ ] T031 [US2] Contract test for POST /ingest endpoint in tests/integration/test_ingest_api.py

### Implementation for User Story 2

- [x] T032 [P] [US2] Create `src/ingestion/parser.py` for markdown parsing and cleaning
- [x] T033 [P] [US2] Create `src/ingestion/docusaurus.py` for directory traversal
- [x] T034 [P] [US2] Create `src/ingestion/chunking.py` with text chunking strategies
- [x] T035 [US2] Integrate embedding service with chunking
- [x] T036 [US2] Implement Qdrant Cloud storage for embeddings
- [x] T037 [US2] Implement Neon Postgres storage for chunk metadata
- [x] T038 [US2] Create ingestion job tracking with IngestionJob entity
- [x] T039 [US2] Implement POST /ingest endpoint in `src/api/routes/ingest.py`

**Checkpoint**: User Story 2 complete - content ingestion works for all 4 modules

---

## Phase 5: User Story 3 - Selected-Text Querying (Priority: P2)

**Goal**: Students can ask questions about specific selected text without global retrieval

**Independent Test**: POST /chat/selection with selection + query returns response based only on selection

### Tests for User Story 3

- [ ] T040 [US3] Contract test for POST /chat/selection endpoint in tests/integration/test_selection_api.py

### Implementation for User Story 3

- [x] T041 [US3] Create SelectionChatRequest schema in `src/models/schemas.py`
- [x] T042 [US3] Implement selection mode prompt template (no retrieval fallback)
- [x] T043 [US3] Implement POST /chat/selection endpoint in `src/api/routes/selection.py`
- [x] T044 [US3] Add validation for selection text length (min 10 chars, max 8000 chars)

**Checkpoint**: User Story 3 complete - selection mode works independently

---

## Phase 6: User Story 4 - System Health Monitoring (Priority: P2)

**Goal**: Operators can verify backend health and service connectivity

**Independent Test**: GET /health returns status of all connected services

### Tests for User Story 4

- [ ] T045 [US4] Contract test for GET /health endpoint in tests/integration/test_health_api.py

### Implementation for User Story 4

- [x] T046 [US4] Implement Qdrant Cloud connection check
- [x] T047 [US4] Implement Neon Postgres connection check
- [x] T048 [US4] Implement OpenAI API access verification
- [x] T049 [US4] Implement GET /health endpoint in `src/api/routes/health.py`
- [x] T050 [US4] Add startup sequence validation per constitution

**Checkpoint**: User Story 4 complete - health monitoring works

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T051 [P] Create `src/main.py` FastAPI application entry point
- [x] T052 [P] Create `src/api/dependencies.py` with route dependencies
- [x] T053 [P] Add comprehensive docstrings for all public functions
- [x] T054 [P] Create pytest configuration in tests/conftest.py
- [ ] T055 Run full test suite and achieve 80% coverage
- [ ] T056 Validate quickstart.md setup instructions
- [ ] T057 [P] Update README.md with complete documentation
- [ ] T058 Security hardening review (no hardcoded secrets)
- [ ] T059 Performance validation (response under 5 seconds)

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|-----------|--------|
| Phase 1 (Setup) | None | Phase 2 |
| Phase 2 (Foundational) | Phase 1 | All User Stories |
| Phase 3 (US1 - Query) | Phase 2 | Phase 7 |
| Phase 4 (US2 - Ingest) | Phase 2 | Phase 7 |
| Phase 5 (US3 - Selection) | Phase 2 | Phase 7 |
| Phase 6 (US4 - Health) | Phase 2 | Phase 7 |
| Phase 7 (Polish) | Phases 3-6 | None |

### User Story Dependencies

| User Story | Depends On | Can Start After |
|------------|-----------|-----------------|
| US1 - Query | Phase 2 | Phase 2 complete |
| US2 - Ingest | Phase 2 | Phase 2 complete |
| US3 - Selection | Phase 2 | Phase 2 complete |
| US4 - Health | Phase 2 | Phase 2 complete |

### Parallel Opportunities

- All Setup tasks (T001-T006) marked [P] can run in parallel
- All Foundational tasks (T007-T016) marked [P] can run in parallel
- Once Foundational phase completes, all user stories can start in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Polish phase → Final delivery

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
