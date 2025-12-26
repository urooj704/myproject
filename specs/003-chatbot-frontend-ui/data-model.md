# Data Model: Chatbot Frontend UI & Icon

## Overview

This feature is a pure frontend UI implementation with no data entities or backend components.

## UI Components (Non-Data)

| Component | Type | Properties | Notes |
|-----------|------|------------|-------|
| Navbar | Layout | Fixed position, shadow, border | CSS-only component |
| Sidebar | Layout | Navigation items, hover states | CSS-only component |
| Chat Area | Layout | Message container, scrollable | CSS-only component |
| Footer | Layout | Fixed position, light background | CSS-only component |
| User Message | Component | Deep teal bg, white text, rounded | Message bubble |
| Bot Message | Component | Light gray bg, dark text, rounded | Message bubble |
| Code Block | Component | Gray bg, shadow, monospace font | Content formatting |
| Blockquote | Component | Left border, rounded corners | Content formatting |
| Table | Component | Full-width, borders, hover rows | Content formatting |
| Chatbot Icon | Component | SVG, scalable, deep teal | Navigation/branding |

## No Data Entities Required

This feature produces static assets only:
- CSS stylesheet
- SVG icon
- HTML demo page

No data persistence, API contracts, or backend integration is needed.
