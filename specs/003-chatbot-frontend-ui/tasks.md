# Tasks: Chatbot Frontend UI & Icon

**Input**: Design documents from `/specs/003-chatbot-frontend-ui/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md
**Tests**: None requested (visual/manual testing only)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create directory structure per plan.md: src/styles/, src/components/, src/pages/
- [X] T002 Create src/styles/chatbot.css with CSS custom properties section placeholder

---

## Phase 2: Foundational (Design Tokens)

**Purpose**: CSS custom properties for colors, typography, spacing, shadows

**⚠️ CRITICAL**: Design tokens MUST be complete before any UI component work

- [X] T003 Define color palette CSS custom properties in src/styles/chatbot.css
- [X] T004 Define typography CSS custom properties in src/styles/chatbot.css
- [X] T005 Define spacing scale CSS custom properties in src/styles/chatbot.css
- [X] T006 Define border radius CSS custom properties in src/styles/chatbot.css
- [X] T007 Define shadow CSS custom properties in src/styles/chatbot.css

**Checkpoint**: Design tokens ready - UI component implementation can now begin

---

## Phase 3: User Story 1 - View Chat Interface (Priority: P1) 🎯 MVP

**Goal**: Implement the three-area layout (navbar, sidebar, chat area) with footer

**Independent Test**: Open chatbot.html and visually confirm navbar, sidebar, chat area, and footer are present and properly positioned

### Implementation for User Story 1

- [X] T008 [US1] Add base element styles in src/styles/chatbot.css (headings, links)
- [X] T009 [US1] Add navbar styles in src/styles/chatbot.css
- [X] T010 [US1] Add sidebar styles in src/styles/chatbot.css
- [X] T011 [US1] Add chat area styles in src/styles/chatbot.css
- [X] T012 [US1] Add footer styles in src/styles/chatbot.css
- [X] T013 [US1] Create src/pages/chatbot.html with HTML structure

**Checkpoint**: User Story 1 complete - layout visible and properly structured

---

## Phase 4: User Story 2 - Identify Messages (Priority: P1)

**Goal**: Implement user and bot message bubbles with distinct styling

**Independent Test**: Verify user messages have deep teal (#0d7377) background with white text, and bot messages have light gray background with dark text

### Implementation for User Story 2

- [X] T014 [P] [US2] Add message bubble base styles in src/styles/chatbot.css
- [X] T015 [US2] Add user message styles in src/styles/chatbot.css
- [X] T016 [US2] Add bot message styles in src/styles/chatbot.css
- [X] T017 [US2] Update src/pages/chatbot.html with example messages

**Checkpoint**: User Story 2 complete - messages are visually distinct

---

## Phase 5: User Story 3 - Read Formatted Content (Priority: P2)

**Goal**: Implement code blocks, blockquotes, and tables for content within messages

**Independent Test**: Verify code blocks have soft gray background, blockquotes have left accent border, tables span full width

### Implementation for User Story 3

- [X] T018 [P] [US3] Add code block styles in src/styles/chatbot.css
- [X] T019 [US3] Add blockquote styles in src/styles/chatbot.css
- [X] T020 [US3] Add table styles in src/styles/chatbot.css
- [X] T021 [US3] Update src/pages/chatbot.html with formatted content examples

**Checkpoint**: User Story 3 complete - formatted content renders correctly

---

## Phase 6: User Story 4 - Navigate Sidebar (Priority: P2)

**Goal**: Implement sidebar navigation with hover and active states

**Independent Test**: Hover over sidebar items to verify rounded hover state, click to verify active highlight

### Implementation for User Story 4

- [X] T022 [P] [US4] Add sidebar navigation item base styles in src/styles/chatbot.css
- [X] T023 [US4] Add sidebar hover styles in src/styles/chatbot.css
- [X] T024 [US4] Add sidebar active styles in src/styles/chatbot.css
- [X] T025 [US4] Update src/pages/chatbot.html with navigation items

**Checkpoint**: User Story 4 complete - sidebar navigation works with visual feedback

---

## Phase 7: User Story 5 - Use Across Devices (Priority: P3)

**Goal**: Ensure layout adapts correctly to tablet viewport (768px - 1024px)

**Independent Test**: Resize viewport to tablet width and verify layout remains functional without horizontal scroll

### Implementation for User Story 5

- [X] T026 [P] [US5] Add tablet breakpoint styles in src/styles/chatbot.css
- [X] T027 [US5] Add desktop breakpoint styles in src/styles/chatbot.css
- [X] T028 [US5] Add chat message responsive styles in src/styles/chatbot.css

**Checkpoint**: User Story 5 complete - layout responsive at tablet and desktop

---

## Phase 8: Chatbot Icon Design

**Goal**: Create scalable SVG chatbot icon

- [X] T029 Create src/components/chatbot-icon.svg with chat bubble and robot face
- [X] T030 Add icon styling classes in src/styles/chatbot.css
- [X] T031 Update src/pages/chatbot.html to include icon in navbar

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements and validation

- [X] T032 Add empty state styling for chat area in src/styles/chatbot.css
- [X] T033 Add final polish to src/pages/chatbot.html with complete demo
- [X] T034 Verify all design tokens are used consistently
- [X] T035 Validate against spec.md requirements checklist
- [X] T036 Update quickstart.md with final file paths

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
- **Chatbot Icon (Phase 8)**: Can start after US1 (needs navbar)
- **Polish (Phase 9)**: Depends on all user stories being complete

### User Story Dependencies

| Story | Priority | Depends On | Independent Test |
|-------|----------|------------|------------------|
| US1: View Chat Interface | P1 | Foundational (T2) | Layout visible |
| US2: Identify Messages | P1 | Foundational (T2) | Messages distinct |
| US3: Read Formatted Content | P2 | Foundational (T2) | Code/tables render |
| US4: Navigate Sidebar | P2 | Foundational (T2) | Hover/active states |
| US5: Use Across Devices | P3 | Foundational (T2) | Responsive layout |

### Within Each User Story

- Tasks marked [P] can run in parallel (different files)
- Non-[P] tasks depend on previous tasks completing
- Story complete before moving to next priority

### Parallel Opportunities

- All Foundational tasks (T003-T007) can run in parallel
- Once Foundational completes, US1-US5 can proceed in parallel (if multiple developers)
- US1 (layout) should complete before icon integration

---

## Parallel Example: Foundational Phase

```bash
Task: "Define color palette CSS custom properties in src/styles/chatbot.css"
Task: "Define typography CSS custom properties in src/styles/chatbot.css"
Task: "Define spacing scale CSS custom properties in src/styles/chatbot.css"
Task: "Define border radius CSS custom properties in src/styles/chatbot.css"
Task: "Define shadow CSS custom properties in src/styles/chatbot.css"
```

All five tasks (T003-T007) can execute in parallel since they write to the same file with different sections.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test layout independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Add Icon → Final polish

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 + Icon
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Stories 4-5
3. Stories complete and integrate independently

---

## Task Summary

| Phase | Task Count | Description |
|-------|------------|-------------|
| Phase 1: Setup | 2 | Directory structure, CSS file |
| Phase 2: Foundational | 5 | Design tokens (colors, typography, spacing, radius, shadows) |
| Phase 3: US1 View Interface | 6 | Layout (navbar, sidebar, chat area, footer) |
| Phase 4: US2 Messages | 4 | User/bot message bubbles |
| Phase 5: US3 Formatted Content | 4 | Code blocks, blockquotes, tables |
| Phase 6: US4 Sidebar Nav | 4 | Hover states, active highlight |
| Phase 7: US5 Responsiveness | 3 | Tablet/desktop breakpoints |
| Phase 8: Icon | 3 | SVG icon and styling |
| Phase 9: Polish | 5 | Empty state, validation |
| **Total** | **36** | |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Verify visual compliance against spec.md after each story
