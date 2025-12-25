# Physical AI & Humanoid Robotics

A spec-driven course documentation on AI-powered robotics, authored using Docusaurus and structured according to Spec-Kit Plus conventions.

## Course Modules

### Module 1: Python AI Integration with ROS 2

Introduction to ROS 2 (Robot Operating System 2) and how it serves as the nervous system for humanoid robots.

- [Introduction to ROS 2 and the Robotic Nervous System](./modules/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system.md)
- Chapter 02 (Coming Soon)
- Chapter 03 (Coming Soon)

### Module 2: Motion Control & Locomotion

Control theory, kinematics, and dynamics for robotic movement.

- Chapter 01 (Coming Soon)
- Chapter 02 (Coming Soon)
- Chapter 03 (Coming Soon)

### Module 3: Perception & Sensing

Computer vision, sensor fusion, and environmental awareness for humanoid robots.

- Chapter 01 (Coming Soon)
- Chapter 02 (Coming Soon)
- Chapter 03 (Coming Soon)

### Module 4: Vision-Language-Action (VLA) Systems

Advanced multimodal AI that integrates visual perception, natural language understanding, and physical action.

- [Introduction to Vision-Language-Action](./modules/module-04-vision-language-action/chapter-01-intro-vla.md)
- [Voice-to-Action Pipelines](./modules/module-04-vision-language-action/chapter-02-voice-to-action.md)
- [Cognitive Planning from Natural Language](./modules/module-04-vision-language-action/chapter-03-cognitive-planning.md)

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Preview production build
npm run serve
```

### Project Structure

```
docs/
├── modules/
│   ├── module-01-python-ai-ros2/
│   ├── module-02-motion-control-locomotion/
│   ├── module-03-perception-sensing/
│   └── module-04-vision-language-action/
├── docusaurus/
│   ├── docusaurus.config.js
│   └── sidebar.js
└── README.md
```

## Contributing

This course is authored using Spec-Kit Plus conventions. See the [specifications](../../specs/001-course-modules/) for module and chapter requirements.

### Adding a New Chapter

1. Create a new `.md` file in the appropriate module directory
2. Follow the front matter schema:
   ```yaml
   ---
   id: chapter-XX-chapter-slug
   title: Chapter Title
   sidebar_label: Short Label
   ---
   ```
3. Include sections: Overview, Scope, Learning Objectives, Content, Further Reading

## License

MIT License
