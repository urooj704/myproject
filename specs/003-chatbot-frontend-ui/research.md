# Research: Chatbot Frontend UI & Icon

## Design System Best Practices

### CSS Custom Properties (Design Tokens)

**Decision**: Use CSS Custom Properties for all design tokens
**Rationale**:
- Native browser support (all modern browsers)
- Easy theming and customization
- Reduced CSS duplication
- Runtime changes possible without preprocessors

**Alternatives considered**:
- SCSS variables: Not runtime-changeable, require compilation
- Less: Similar limitations to SCSS
- CSS-in-JS: Adds JavaScript dependency unnecessarily

### System Font Stack

**Decision**: Use system font stack for maximum performance and native feel
**Rationale**:
- No network requests for fonts
- Native look and feel on each platform
- Fast rendering (no FOIT/FOUT)
- Best accessibility

**Font stack**:
```css
font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
             'Helvetica Neue', Arial, sans-serif;
```

### Color Accessibility

**Decision**: Ensure WCAG 2.1 AA contrast ratios
**Rationale**:
- Professional documentation requires accessibility compliance
- Improves usability for all users

**Contrast verification**:
- Deep teal (#0d7377) on white: 5.3:1 (passes AA)
- White text on deep teal (#0d7377): 5.3:1 (passes AA)
- Dark text (#1a1a2e) on light gray: 10.9:1 (passes AAA)

## Chatbot Icon Design Patterns

### Icon Shape Options

**Decision**: Rounded speech bubble with minimal robot face
**Rationale**:
- Instantly recognizable as chat-related
- Robot face adds personality without complexity
- Deep teal provides brand consistency
- Simple geometry scales well at small sizes

**Alternatives considered**:
- Pure speech bubble: Less distinctive, generic
- Complex robot: Too detailed for small sizes
- Abstract geometric: Harder to recognize at small sizes

### SVG Best Practices

**Decision**: Single-path SVG with viewBox for scalability
**Rationale**:
- Smallest file size
- Crisp at any size (vector-based)
- Easy to style with CSS
- No external dependencies

**Icon specifications**:
- viewBox: 0 0 64 64 (base size)
- fill: currentColor (allows CSS coloring)
- stroke: none (flat design)
- scalable via width/height CSS properties
