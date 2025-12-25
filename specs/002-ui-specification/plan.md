# Implementation Plan: Docusaurus UI Configuration

**Branch**: `002-ui-specification` | **Date**: 2025-12-23 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-ui-specification/spec.md`

## Summary

Configure Docusaurus UI to meet the UI specification for clean layout, readable typography, collapsible sidebar, and responsive design using minimal CSS. Validate UI consistency across all modules and chapters before publishing.

**Technical Approach**:
- Apply minimal CSS customizations to Docusaurus default theme
- Configure sidebar structure to display modules as top-level categories
- Verify responsive behavior at mobile breakpoint (996px)
- Validate accessibility (keyboard navigation, contrast, screen reader compatibility)

## Technical Context

**Language/Version**: Docusaurus 3.9.2, Node.js v24.x
**Primary Dependencies**: Docusaurus core, React 18, prism-react-renderer
**Storage**: N/A (static site generator, no runtime storage)
**Testing**: `npm run build`, browser dev tools, manual accessibility testing
**Target Platform**: Web browsers (desktop and mobile)
**Project Type**: Documentation website (static site)
**Performance Goals**: Fast page loads (<2s), no cumulative layout shift, minimal bundle size
**Constraints**: Minimal CSS (<50 lines), no third-party frameworks, default Docusaurus theme base
**Scale/Scope**: 12 chapters across 4 modules, single language (English)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle VI: User Interface Design

| Requirement | Status | Evidence |
|-------------|--------|----------|
| Clarity over decoration | PASS | CSS rules focus on readability, not visuals |
| Content-first design | PASS | Layout prioritizes text content |
| Minimal cognitive load | PASS | Clean sidebar, clear hierarchy |
| Consistency across modules | PASS | Single CSS file, shared styles |
| Accessibility by default | PASS | WCAG AA compliance target |
| Neutral academic palette | PASS | Default Docusaurus colors |
| High contrast | PASS | Verify with contrast checker |
| No gradients/icons | PASS | No custom gradients or icons in CSS |
| One accent color | PASS | Single CSS custom property |
| Sans-serif typography | PASS | System fonts via Docusaurus |
| Clear heading hierarchy | PASS | Verify H1-H4 styling |
| Code blocks distinguishable | PASS | Prism theme for syntax highlighting |
| Left sidebar navigation | PASS | Docusaurus default behavior |
| Modules as top-level | PASS | Sidebar configured with categories |
| Collapsible sidebar | PASS | Docusaurus default behavior |
| Responsive layout | PASS | Test at 320px-1920px |
| Keyboard navigable | PASS | Default Docusaurus accessibility |
| No animations | PASS | CSS constraints defined |

### Quality Standards Check

| Standard | Status | Notes |
|----------|--------|-------|
| UI Consistency | PASS | All pages use same CSS |
| Separation of Concerns | PASS | Content (MD) separate from UI (CSS) |
| Precision | PASS | CSS rules are explicit |
| Minimal customization | PASS | <50 lines of custom CSS |

**Gate Result**: PASS - Ready to proceed with implementation

## Project Structure

### Documentation (this feature)

```text
specs/002-ui-specification/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (skipped - no unknowns)
├── data-model.md        # Phase 1 output (skipped - no data entities)
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CSS custom properties)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
docs/
├── docusaurus.config.js     # Docusaurus configuration (sidebar, theme)
├── sidebar.js               # Sidebar structure with module categories
├── src/
│   └── css/
│       └── custom.css       # Minimal CSS customizations (<50 lines)
├── img/
│   └── logo.svg             # Site logo
└── modules/                 # Course content (12 chapters)
    ├── module-01-*/
    ├── module-02-*/
    ├── module-03-*/
    └── module-04-*/
```

**Structure Decision**: Documentation-only feature. No additional source code beyond existing Docusaurus files. Customizations are limited to `docs/src/css/custom.css` per constitution constraints.

## Phase 0: Research (Skipped)

No unknowns requiring research. Technical approach is straightforward:
- Docusaurus default theme already satisfies most requirements
- Minimal CSS customizations documented in UI constitution
- Accessibility baseline via default Docusaurus behavior

## Phase 1: Design & Contracts

### Quickstart Guide

**Purpose**: Provide concise instructions for UI configuration and validation

**Prerequisites**:
- Node.js 18+ installed
- Docusaurus dependencies installed (`cd docs && npm install`)

**Quick Validation Commands**:

```bash
# Start development server
cd docs && npm start

# Build production site
cd docs && npm run build

# Validate CSS is minimal (<50 lines)
wc -l docs/src/css/custom.css
```

**Configuration Files**:

| File | Purpose | Customization Level |
|------|---------|---------------------|
| `docusaurus.config.js` | Site configuration | Moderate |
| `sidebar.js` | Navigation structure | Moderate |
| `custom.css` | Visual styling | Minimal |

### Contracts: CSS Custom Properties

**Purpose**: Define minimal CSS custom properties for consistent UI

**Location**: `docs/src/css/custom.css`

```css
:root {
  /* Academic color palette - minimal, neutral */
  --ifm-color-primary: #2c3e50;
  --ifm-color-primary-dark: #34495e;
  --ifm-color-primary-darker: #2c3e50;
  --ifm-color-primary-light: #5d6d7e;

  /* Typography - system fonts for clean reading */
  --ifm-font-family-base: system-ui, -apple-system, sans-serif;

  /* Spacing - consistent rhythm */
  --ifm-leading: 1.7;
  --ifm-leading-desktop: 1.7;

  /* Code blocks - distinct from prose */
  --ifm-code-font-size: 90%;
  --docusaurus-highlight-code-border-radius: 4px;
}

/* Minimal overrides - prefer defaults */
.docusaurus-sidebar {
  --ifm-sidebar-width: 280px;
}

/* Responsive breakpoints - Docusaurus default (996px) */
@media (max-width: 996px) {
  .docusaurus-sidebar {
    /* Mobile sidebar behavior */
  }
}
```

**Key Principles Applied**:
1. One accent color (#2c3e50 - slate blue)
2. System fonts for clean typography
3. Comfortable line height (1.7)
4. Distinct code styling
5. No gradients or visual effects

## Phase 2: Tasks

**Output**: Tasks generated by `/sp.tasks` command (not created by `/sp.plan`)

---

## Complexity Tracking

> Not applicable - no constitution violations requiring justification

---

## Validation Checklist

Before implementation, verify:

- [ ] Docusaurus default theme is base (no custom theme)
- [ ] CSS customizations <50 lines
- [ ] No third-party CSS frameworks
- [ ] No animations or visual effects
- [ ] Sidebar shows modules as categories
- [ ] Code blocks use Prism highlighting
- [ ] Responsive at 320px-1920px
- [ ] Keyboard navigation works
- [ ] Contrast meets WCAG AA
