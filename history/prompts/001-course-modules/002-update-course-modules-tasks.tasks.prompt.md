---
id: '002'
title: Update Course Modules Tasks
stage: tasks
date: '2025-12-23'
surface: agent
model: claude-sonnet-4-5-20250929
feature: course-modules
branch: 001-course-modules
user: king
command: /sp.tasks
labels: [tasks,documentation,modules,clarified]
links:
  spec: specs/001-course-modules/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-course-modules/tasks.md
  - specs/001-course-modules/contracts/sidebar.json
tests: []
---

## Prompt

$ARGUMENTS

## Response snapshot

Regenerated tasks.md after clarification session established module themes:

**Updates made:**
- Renamed module-02-tbd → module-02-motion-control-locomotion
- Renamed module-03-tbd → module-03-perception-sensing
- Updated all task file paths to use new module directory names
- Updated sidebar.json contract with theme names
- Updated plan.md content structure and sidebar configuration

**Task structure (37 tasks, 7 phases):**

| Phase | Tasks | Focus |
|-------|-------|-------|
| 1 | 4 | Docusaurus setup |
| 2 | 4 | Structure validation |
| 3 | 5 | User Story 1 (Module 1 completion) |
| 4 | 4 | User Story 2 (Module 4 validation) |
| 5 | 4 | User Story 3 (completeness validation) |
| 6 | 11 | User Story 4 (Modules 2-3 completion) |
| 7 | 5 | Polish & cross-cutting |

## Outcome

- ✅ Impact: Regenerated tasks with clarified module themes from /sp.clarify session
- 🧪 Tests: N/A
- 📁 Files: specs/001-course-modules/tasks.md (updated), contracts/sidebar.json (updated)
- 🔁 Next prompts: Execute tasks or /sp.implement
- 🧠 Reflection: Tasks now have correct module paths reflecting clarified themes

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
