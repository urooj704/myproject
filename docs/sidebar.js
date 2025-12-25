// @ts-check
// Docusaurus sidebar configuration for course modules

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  courseSidebar: [
    {
      type: 'category',
      label: 'Module 1: Python AI Integration with ROS 2',
      items: [
        'module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system',
        'module-01-python-ai-ros2/chapter-02-python-ai-integration',
        'module-01-python-ai-ros2/chapter-03-ros2-deployment',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Motion Control & Locomotion',
      items: [
        'module-02-motion-control-locomotion/chapter-01-robot-kinematics-dynamics',
        'module-02-motion-control-locomotion/chapter-02-control-theory',
        'module-02-motion-control-locomotion/chapter-03-bipedal-locomotion',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: Perception & Sensing',
      items: [
        'module-03-perception-sensing/chapter-01-computer-vision-fundamentals',
        'module-03-perception-sensing/chapter-02-sensor-types',
        'module-03-perception-sensing/chapter-03-sensor-fusion',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA) Systems',
      items: [
        'module-04-vision-language-action/chapter-01-intro-vla',
        'module-04-vision-language-action/chapter-02-voice-to-action',
        'module-04-vision-language-action/chapter-03-cognitive-planning',
      ],
    },
  ],
};

module.exports = sidebars;
