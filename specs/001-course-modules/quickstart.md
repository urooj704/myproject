# Quickstart: Course Documentation Authoring

This guide helps authors get started with creating content for the Physical AI & Humanoid Robotics course.

## Prerequisites

- Node.js 18+ (for Docusaurus)
- Git
- Markdown editor (VS Code recommended with MDX support)

## Initial Setup

```bash
# Clone the repository
git clone <repo-url>
cd book

# Install Docusaurus dependencies
npm install

# Start local development server
npm start
```

## Creating a New Chapter

### 1. Create the Chapter File

Create a new `.md` file in the appropriate module directory:

```text
docs/modules/module-01-python-ai-ros2/
└── chapter-02-your-chapter.md
```

### 2. Add Required Front Matter

```yaml
---
id: chapter-02-your-chapter
title: Your Chapter Title
sidebar_label: Short Label
---

# Your Chapter Title

## Overview

[Brief description of chapter scope]

## Learning Objectives

- [Objective 1]
- [Objective 2]
- [Objective 3]
```

### 3. Write Content

Follow these guidelines:

- Start with conceptual overview before details
- Use clear headings for each section
- Include examples to illustrate concepts
- Add verification sources for technical claims
- End with exercises or summary

## Module Structure

Each module follows this pattern:

```text
modules/
└── module-[NN]-[theme]/
    ├── chapter-01-[topic-1].md    # Scoped chapter
    ├── chapter-02-[topic-2].md    # Scoped chapter
    └── chapter-03-[topic-3].md    # Scoped chapter
```

## Chapter Scope Guidelines

For each chapter, define:

- **In Scope**: What topics this chapter covers
- **Out of Scope**: What this chapter explicitly does NOT cover
- **Prerequisites**: What learners should know before this chapter
- **Next Steps**: How this chapter connects to subsequent content

## Quality Checklist

Before marking a chapter complete:

- [ ] Concepts explained before implementation details
- [ ] All technical claims have verifiable sources
- [ ] Terminology consistent with other chapters
- [ ] No scope overlap with other modules
- [ ] Front matter complete (id, title, sidebar_label)
- [ ] Docusaurus build succeeds with `npm run build`
- [ ] No broken internal links

## Docusaurus Commands

```bash
# Start development server with hot reload
npm start

# Build static site
npm run build

# Check for broken links
npm run build

# Preview production build locally
npm run serve
```

## Common Issues

### Sidebar Not Showing New Chapter

Ensure:
1. File is in correct module directory
2. Filename follows `chapter-NN-*.md` pattern
3. Restart development server

### Build Errors

Check:
1. Front matter YAML syntax (use online YAML validator)
2. No broken Markdown links
3. All referenced files exist

## File Naming Reference

| Component | Pattern | Example |
|-----------|---------|---------|
| Module directory | `module-[NN]-[theme]` | `module-01-python-ai-ros2` |
| Chapter file | `chapter-[NN]-[title].md` | `chapter-01-intro-ros2.md` |
| Chapter ID | `chapter-[NN]-[slug]` | `chapter-01-intro-ros2` |

## Next Steps

- Review the [constitution](../.specify/memory/constitution.md) for quality standards
- Check the [specification](spec.md) for module and chapter scopes
- Refer to existing chapters for content patterns
