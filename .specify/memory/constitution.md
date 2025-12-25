<!--
  Sync Impact Report
  ==================
  Version change: 1.0.0 → 1.1.0
  Modified principles: N/A (principles I-V unchanged)
  Added principles:
    - VI. User Interface Design (comprehensive UI constitution from user input)
  Added sections:
    - Visual Design Rules
    - Typography
    - Layout & Navigation
    - Content Presentation
    - Responsiveness & Accessibility
  Modified sections:
    - Constraints: Added UI-specific constraints
    - Quality Standards: Added UI quality standards
  Removed sections: N/A
  Templates requiring updates: N/A (templates already compatible)
  Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics — Spec-Driven Course Documentation Constitution

## Core Principles

### I. Authoritative Verifiability

All technical claims MUST be grounded in authoritative and verifiable sources. Every factual assertion about AI algorithms, robotic systems, or software architectures must be traceable to trusted documentation, peer-reviewed literature, or official specifications. No unsubstantiated claims or speculative descriptions may appear in course content.

**Rationale**: Educational content must be trustworthy. Readers rely on course materials to build foundational knowledge that informs their professional practice. Inaccurate claims propagate through generations of learners.

### II. Conceptual Clarity

Conceptual understanding MUST precede implementation detail. Each module and chapter must establish clear mental models before introducing technical mechanisms. Abstract concepts are explained concretely, with analogies and visualizations where they aid comprehension. Code and technical procedures serve to illustrate principles, not replace them.

**Rationale**: Deep understanding enables transfer. Students who grasp underlying principles can adapt to new frameworks and technologies. Those who only memorize procedures are limited to specific toolchains.

### III. Modular Spec-Driven Structure

All modules and chapters MUST follow Spec-Kit Plus conventions with explicit separation of constitution, specifications, requirements, and content. Each module MUST have a declared scope with explicit in-scope and out-of-summary boundaries. No undocumented assumptions or scope leakage between modules is permitted.

**Rationale**: Modularity enables maintainability and reuse. Clear specifications allow independent evolution of content without cascading changes. Explicit scope boundaries prevent feature creep and maintain focus.

### IV. Terminology Consistency

Terminology, tone, and structural conventions MUST remain consistent throughout all content. Once a term is defined, it is used consistently. Synonyms are avoided when they introduce ambiguity. Domain-specific vocabulary is introduced with explicit definitions before use.

**Rationale**: Consistency reduces cognitive load for readers. Inconsistent terminology creates false distinctions and confuses learners. Professional documentation maintains lexical discipline.

### V. Reproducible Maintainability

Content MUST be structured for long-term maintainability and reproducibility. All external references MUST be archived or archived equivalents. Build processes MUST be deterministic and reproducible. Version control MUST track all changes with meaningful commit messages.

**Rationale**: Documentation degrades without maintenance. Reproducible builds ensure that future editors can make changes without introducing inconsistencies. Archived references prevent link rot from degrading content value.

### VI. User Interface Design

The Docusaurus-based documentation interface MUST adhere to these UI principles to ensure a clean, readable, and professional learning experience for a technical audience.

**Core UI Principles**:
- Clarity over decoration
- Content-first design
- Minimal cognitive load
- Consistency across all modules and chapters
- Accessibility and readability by default

**Visual Design Rules**:
- Use a neutral, academic color palette
- High contrast between text and background
- Avoid visual noise, gradients, and excessive icons
- One primary accent color only (used sparingly)

**Typography**:
- Sans-serif fonts for body text
- Clear hierarchy for headings (H1-H4)
- Comfortable line length and spacing for long reading
- Code blocks must be clearly distinguishable

**Layout & Navigation**:
- Left sidebar as the primary navigation
- Modules as top-level categories
- Chapters clearly numbered and ordered
- Sidebar must be collapsible
- No deep nesting beyond chapters

**Content Presentation**:
- Consistent spacing between sections
- Use headings instead of visual separators
- Prefer lists and diagrams over long paragraphs
- Avoid animations or distractions

**Responsiveness & Accessibility**:
- Fully responsive on desktop and mobile
- Keyboard navigable
- Readable without zoom
- No reliance on color alone to convey meaning

**Rationale**: The UI is the delivery mechanism for all course content. Poor UI choices undermine even excellent content. A distraction-free, accessible interface respects learners' cognitive resources and supports extended study sessions.

## Quality Standards

All course content MUST meet these quality standards:

- **Verifiability**: Every technical claim must have an authoritative source that can be verified by readers. Claims about algorithms, benchmarks, or specifications must reference official documentation or peer-reviewed sources.

- **Separation of Concerns**: Constitution defines principles, specifications define requirements, and content implements learning objectives. No conflation of these layers is permitted.

- **Attribution**: All external ideas, diagrams, or data must be properly attributed. Plagiarism is strictly prohibited. Direct quotations require citation; paraphrases require attribution of origin.

- **Vendor Neutrality**: Content must remain vendor-neutral unless explicitly scoped to a specific framework or platform. General concepts are taught before tool-specific implementations.

- **Precision**: Writing must be precise, instructional, and technically correct. Ambiguous language is eliminated in favor of explicit statements. Code examples must be correct and follow established best practices.

- **UI Consistency**: All Docusaurus content must follow the visual design rules, typography standards, and layout conventions defined in Principle VI. Custom CSS must be minimal and serve accessibility or readability purposes only.

## Constraints

- **Documentation Framework**: Content MUST be built using Docusaurus and deployed according to Docusaurus conventions.

- **File Format**: All content files MUST be Markdown (`.md`) with valid front matter where required by the build system.

- **Module Conventions**: Modules and chapters MUST follow Spec-Kit Plus directory and file naming conventions as defined in `.specify/templates/`.

- **Scope Discipline**: No undocumented assumptions or scope leakage between modules. Cross-module dependencies must be explicitly declared in specifications.

- **Specification Intent**: Specifications define intent only; implementation details are determined during content creation. Specifications may not prescribe specific wording or structure.

- **UI Constraints**:
  - Use default Docusaurus theme as the base
  - Minimal custom CSS
  - No third-party UI frameworks
  - No heavy animations or effects
  - No visual noise, gradients, or excessive icons
  - One primary accent color only, used sparingly

## Success Criteria

All modules and chapters MUST satisfy these success criteria before publication:

- Alignment: All modules and chapters align with their specifications in `specs/<module>/spec.md`.

- Coherence: Content is coherent, navigable, and publication-ready. Readers can follow learning paths without confusion.

- Build Validation: Docusaurus build succeeds without errors or warnings. All internal links resolve correctly.

- Educational Readiness: Content is suitable for public release and long-term educational use. It must be accessible to the target audience of computer science students and software engineers with beginner-to-intermediate knowledge.

- UI Compliance: Interface follows all visual design rules, typography standards, layout conventions, and accessibility requirements from Principle VI.

## Governance

This constitution is the authoritative source for all project standards and supersedes all other instructions. Any deviation from these principles requires explicit revision of this document.

**Amendment Procedure**:
- Proposals for constitutional changes must be submitted as formal amendments.
- Amendments require documentation of the rationale and impact on existing content.
- Major amendments (MAJOR version changes) require review and approval.
- Minor amendments (MINOR version changes) may be adopted by the project lead.
- Patch amendments (PATCH version changes) may be made for clarifications, typo fixes, or non-semantic refinements.

**Versioning Policy**:
- MAJOR: Backward-incompatible governance changes, principle removals, or redefinitions.
- MINOR: New principles added or materially expanded guidance.
- PATCH: Clarifications, wording improvements, typo fixes, or non-semantic refinements.

**Compliance Review**:
- All content contributions must verify compliance with these principles.
- Specifications must be reviewed against constitution standards before approval.
- Build processes must validate structural compliance automatically where possible.
- UI implementations must be reviewed against Principle VI standards.

**Version**: 1.1.0 | **Ratified**: 2025-12-23 | **Last Amended**: 2025-12-23
