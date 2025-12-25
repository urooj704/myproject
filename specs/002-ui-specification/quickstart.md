# Quickstart: Docusaurus UI Configuration

## Purpose

Configure and validate the Docusaurus UI to meet the UI specification for clean layout, readable typography, collapsible sidebar, and responsive design.

## Prerequisites

- Node.js 18+ installed
- Docusaurus dependencies installed (`cd docs && npm install`)

## Quick Validation

### Start Development Server

```bash
cd docs
npm start -- --port 3002 --no-open
```

Access at http://localhost:3002

### Build Production Site

```bash
cd docs
npm run build
```

### Verify CSS is Minimal (<50 lines)

```bash
wc -l docs/src/css/custom.css
# Expected: 42 lines or fewer
```

## CSS Configuration

**File**: `docs/src/css/custom.css`

**Key Customizations**:
1. Single accent color (#2c3e50 - slate)
2. System fonts for readability
3. Line height 1.7 for comfortable reading
4. Code blocks with light gray background

## Validation Checklist

| Check | Command | Expected |
|-------|---------|----------|
| Sidebar shows modules | Manual inspection | 4 module categories |
| Chapters numbered | Manual inspection | Ordered chapters |
| Responsive at 320px | Resize browser | Content reflows |
| Keyboard navigation | Tab through page | Focus visible |
| Code distinct | View any chapter | Light gray background |

## Accessibility Validation

1. **Contrast**: Use browser dev tools to verify text meets WCAG AA (4.5:1)
2. **Keyboard**: Tab through navigation, verify focus indicator
3. **Screen reader**: Verify heading hierarchy (H1 > H2 > H3)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Sidebar not collapsing | Check Docusaurus version (3.x default) |
| Code blocks not distinct | Verify custom.css is loaded |
| Mobile layout broken | Check viewport meta tag in docusaurus.config.js |
| Focus indicator missing | Browser default should show outline |

## Next Steps

After validation, run `/sp.tasks` to generate implementation tasks for any remaining UI work.
