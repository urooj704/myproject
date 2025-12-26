# Implementation Plan: Chatbot Frontend UI & Icon

**Branch**: `003-chatbot-frontend-ui` | **Date**: 2025-12-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/sp.specify` command

## Summary

Design and implement a modern, professional chatbot frontend interface with a matching chatbot icon using a deep teal (#0d7377) design system. The implementation will consist of:
- CSS design tokens (colors, typography, spacing, shadows)
- HTML layout structure (navbar, sidebar, chat area, footer)
- Chat bubble components (user and bot message styles)
- Content presentation components (code blocks, blockquotes, tables)
- SVG chatbot icon (scalable for navbar and sidebar use)

## Technical Context

**Language/Version**: HTML5, CSS3 (no JavaScript framework required)
**Primary Dependencies**: None (vanilla CSS with CSS Custom Properties for design tokens)
**Storage**: N/A (static frontend assets only)
**Testing**: Visual/Manual testing only (no automated tests for CSS)
**Target Platform**: Web browsers (Chrome, Firefox, Safari, Edge on desktop and tablet)
**Project Type**: Single web page/static component
**Performance Goals**: Minimal - single stylesheet under 10KB, SVG icon under 2KB
**Constraints**:
- Must use system fonts
- Deep teal (#0d7377) as primary accent
- No JavaScript required for layout
- Icon must be pure SVG (no external assets)
**Scale/Scope**: Single chat interface page

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| VI. User Interface Design | Clarity over decoration | PASS | Deep teal theme with clean, minimal design |
| VI. User Interface Design | Content-first design | PASS | Chat interface prioritized over decorative elements |
| VI. Visual Design Rules | One primary accent color only | PASS | Deep teal (#0d7377) is the single accent color |
| VI. Visual Design Rules | High contrast text | PASS | White text on deep teal, dark text on light gray |
| VI. Typography | Sans-serif system fonts | PASS | Uses system fonts as specified |
| VI. Typography | Clear heading hierarchy | PASS | H1-H4 with darker color (#1a1a2e) |
| VI. Layout & Navigation | Sidebar navigation | PASS | Left sidebar with hover/active states |
| VI. Content Presentation | Consistent spacing | PASS | 1.75 line-height, smooth message spacing |
| VI. Responsiveness | Desktop and tablet | PASS | Responsive layout in requirements |
| VI. Accessibility | No color alone for meaning | PASS | Messages distinguished by position + color |

**Result**: PASS - All constitution requirements satisfied

## Project Structure

### Documentation (this feature)

```text
specs/003-chatbot-frontend-ui/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output
├── data-model.md        # N/A (no data entities for UI)
├── quickstart.md        # Phase 1 output
└── icon/                # Chatbot icon source files
    └── chatbot-icon.svg
```

### Source Code (repository root)

```text
# Web static assets
src/
├── styles/
│   └── chatbot.css      # Main stylesheet with design tokens
├── components/
│   └── chatbot-icon.svg # Scalable chatbot icon
└── pages/
    └── chatbot.html     # Demo page showcasing the interface

# Alternative: Docusaurus integration (if deploying to docs site)
docs/src/
└── css/
    └── custom.css       # Extended customizations for Docusaurus
```

**Structure Decision**: The feature will produce a standalone CSS stylesheet and SVG icon that can be:
1. Used as a standalone component in any web project
2. Integrated into the existing Docusaurus documentation site via `docs/src/css/custom.css`

## Complexity Tracking

No constitution violations requiring justification.

## Phases

### Phase 1: Design System Setup

**Objective**: Define CSS custom properties (design tokens) for colors, typography, spacing, shadows, and hover states.

**Deliverables**:
- CSS custom properties for color palette
- Typography rules (system fonts, 16px base, 1.75 line-height)
- Spacing scale
- Border radius values
- Shadow definitions
- Hover state transitions

### Phase 2: Layout Structure

**Objective**: Implement the three-area layout (navbar, sidebar, chat area) with footer.

**Deliverables**:
- Navbar styles (subtle shadow, thin bottom border)
- Sidebar styles (rounded hover states, active highlight)
- Main content area centering and responsiveness
- Footer styles (light gray background)

### Phase 3: Chatbot UI Implementation

**Objective**: Build chat message bubbles and content formatting.

**Deliverables**:
- User message styles (deep teal background, white text)
- Bot message styles (light gray background, dark text)
- Chat bubble border-radius and spacing
- Inline link styles (underline on hover only)
- Code block styles (soft gray background, subtle shadow)
- Blockquote styles (left accent border, rounded corners)

### Phase 4: Data Presentation Components

**Objective**: Implement table styles for content within chat messages.

**Deliverables**:
- Full-width table styles
- Clean border styling
- Row hover effects

### Phase 5: Chatbot Icon Design

**Objective**: Create a scalable SVG chatbot icon.

**Deliverables**:
- SVG source file with chat bubble shape
- Minimal robot face or abstract AI symbol
- Deep teal fill with white accents
- Multiple viewBox sizes for navbar/sidebar use

### Phase 6: Responsiveness

**Objective**: Ensure layout adapts correctly to tablet viewport.

**Deliverables**:
- Desktop breakpoint (>= 1024px) styles
- Tablet breakpoint (768px - 1023px) styles
- Responsive chat area adjustments
