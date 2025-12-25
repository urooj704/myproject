# Course Modules Overview

This directory contains all course modules for the Physical AI & Humanoid Robotics course.

## Module Dependency Diagram

```
                    ┌─────────────────────────┐
                    │  Physical AI Foundation │
                    │     (Prerequisites)     │
                    └───────────┬─────────────┘
                                │
            ┌───────────────────┼───────────────────┐
            │                   │                   │
            ▼                   ▼                   ▼
    ┌───────────────┐   ┌───────────────┐   ┌───────────────┐
    │   Module 1    │   │   Module 2    │   │   Module 3    │
    │  Python AI    │   │   Motion      │   │  Perception   │
    │  Integration  │   │  Control &    │   │  & Sensing    │
    │  with ROS 2   │   │  Locomotion   │   │               │
    └───────┬───────┘   └───────┬───────┘   └───────┬───────┘
            │                   │                   │
            └───────────────────┼───────────────────┘
                                │
                                ▼
                    ┌─────────────────────────┐
                    │       Module 4          │
                    │ Vision-Language-Action  │
                    │      (Advanced)         │
                    └─────────────────────────┘
```

## Module Descriptions

### Module 1: Python AI Integration with ROS 2

**Theme**: Foundational robotics framework

Chapters:
1. Introduction to ROS 2 and the Robotic Nervous System
2. Python AI Integration with ROS 2
3. ROS 2 Deployment and Scaling

**Prerequisites**: None

---

### Module 2: Motion Control & Locomotion

**Theme**: Control theory and robotic movement

Chapters:
1. Robot Kinematics and Dynamics
2. Control Theory Fundamentals
3. Bipedal Locomotion and Balance

**Prerequisites**: Module 1 recommended

---

### Module 3: Perception & Sensing

**Theme**: Computer vision and sensor integration

Chapters:
1. Computer Vision Fundamentals
2. Sensor Types and Integration
3. Sensor Fusion and Environmental Modeling

**Prerequisites**: Module 1 recommended

---

### Module 4: Vision-Language-Action (VLA) Systems

**Theme**: Advanced multimodal AI

Chapters:
1. Introduction to Vision-Language-Action
2. Voice-to-Action Pipelines
3. Cognitive Planning from Natural Language

**Prerequisites**: Modules 1-3 recommended

---

## File Naming Conventions

- Module directories: `module-[NN]-[theme-slug]/`
- Chapter files: `chapter-[NN]-[topic-slug].md`
- All lowercase, hyphens as separators

## Adding New Chapters

1. Create a new `.md` file in the appropriate module directory
2. Follow the front matter schema from the quickstart guide
3. Include sections: Overview, Scope, Learning Objectives, Content, Further Reading, Related Chapters
4. Update the sidebar in `docs/docusaurus/sidebar.js` if adding new modules

## Cross-References

When referencing chapters from other modules, use relative paths:

```markdown
See [Module 1, Chapter 2](../module-01-python-ai-ros2/chapter-02-python-ai-integration.md)
```
