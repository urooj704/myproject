---
id: '002'
title: UI Constitution Amendment
stage: constitution
date: '2025-12-23'
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: king
command: /sp.constitution
labels: [constitution,ui,amendment,design]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

UI Constitution:
Physical AI & Humanoid Robotics — Docusaurus UI System

Purpose:
Define strict, reusable UI rules to ensure a clean, readable, and professional learning experience for a technical audience using Docusaurus.

Audience:
Computer science students and software engineers consuming long-form technical content.

Core UI Principles:
- Clarity over decoration
- Content-first design
- Minimal cognitive load
- Consistency across all modules and chapters
- Accessibility and readability by default

Visual Design Rules:
- Use a neutral, academic color palette
- High contrast between text and background
- Avoid visual noise, gradients, and excessive icons
- One primary accent color only (used sparingly)

Typography:
- Sans-serif fonts for body text
- Clear hierarchy for headings (H1–H4)
- Comfortable line length and spacing for long reading
- Code blocks must be clearly distinguishable

Layout & Navigation:
- Left sidebar as the primary navigation
- Modules as top-level categories
- Chapters clearly numbered and ordered
- Sidebar must be collapsible
- No deep nesting beyond chapters

Content Presentation:
- Consistent spacing between sections
- Use headings instead of visual separators
- Prefer lists and diagrams over long paragraphs
- Avoid animations or distractions

Responsiveness & Accessibility:
- Fully responsive on desktop and mobile
- Keyboard navigable
- Readable without zoom
- No reliance on color alone to convey meaning

Constraints:
- Use default Docusaurus theme as the base
- Minimal custom CSS
- No third-party UI frameworks
- No heavy animations or effects

Governance:
- This UI constitution is authoritative
- Any UI change must comply with these rules
- UI decisions must not compromise readability or learning

Success Criteria:
- Readers can focus on learning without distraction
- UI remains consistent as content scales
- Sidebar navigation is intuitive and predictable
- Suitable for long study sessions and academic use

## Response snapshot

Amended project constitution to v1.1.0 by adding Principle VI: User Interface Design with comprehensive UI rules for Docusaurus. Updated Quality Standards with UI consistency requirement and Constraints with UI-specific rules. Governance section updated to include UI compliance review.

## Outcome

- ✅ Impact: Constitution now includes comprehensive UI design principles for Docusaurus-based documentation
- 🧪 Tests: N/A (constitutional amendment)
- 📁 Files: 1 modified (.specify/memory/constitution.md)
- 🔁 Next prompts: None
- 🧠 Reflection: UI principles added as new Principle VI, maintaining existing principles I-V unchanged. Templates validated as compatible with new content.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Apply UI principles to existing docs/src/css/custom.css to ensure minimal, compliant styling
