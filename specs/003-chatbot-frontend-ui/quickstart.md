# Quickstart: Chatbot Frontend UI & Icon

This guide provides everything needed to implement the chatbot frontend interface and icon.

## Files Produced

| File | Purpose | Size |
|------|---------|------|
| `src/styles/chatbot.css` | Main stylesheet with design tokens | ~5KB |
| `src/components/chatbot-icon.svg` | Scalable chatbot icon | ~1KB |
| `src/pages/chatbot.html` | Demo page showcasing the interface | ~3KB |

## Integration Options

### Option 1: Standalone

Include the stylesheet in any HTML page:

```html
<link rel="stylesheet" href="src/styles/chatbot.css">
<img src="src/components/chatbot-icon.svg" alt="Chatbot">
```

### Option 2: Docusaurus Integration

Add to `docs/src/css/custom.css`:

```css
@import '../../src/styles/chatbot.css';
```

## Design Tokens Reference

```css
:root {
  /* Primary Colors */
  --color-primary: #0d7377;
  --color-primary-dark: #095456;
  --color-text-light: #ffffff;
  --color-text-dark: #1a1a2e;
  --color-background-light: #f5f5f5;
  --color-code-background: #f0f0f0;

  /* Typography */
  --font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-size-base: 16px;
  --line-height: 1.75;

  /* Spacing */
  --spacing-xs: 0.25rem;
  --spacing-sm: 0.5rem;
  --spacing-md: 1rem;
  --spacing-lg: 1.5rem;
  --spacing-xl: 2rem;

  /* Borders */
  --border-radius-sm: 4px;
  --border-radius-md: 8px;
  --border-radius-lg: 16px;

  /* Shadows */
  --shadow-subtle: 0 1px 3px rgba(0, 0, 0, 0.08);
  --shadow-soft: 0 2px 8px rgba(0, 0, 0, 0.08);
}
```

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

All modern browsers support CSS Custom Properties natively.

## Next Steps

1. Run `/sp.tasks` to generate implementation tasks
2. Create `src/styles/chatbot.css` with design tokens
3. Create `src/components/chatbot-icon.svg`
4. Create `src/pages/chatbot.html` demo page
5. Verify visual compliance against `spec.md` requirements
