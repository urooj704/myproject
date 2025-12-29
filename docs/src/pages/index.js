import React from 'react';
import Link from '@docusaurus/Link';
import Layout from '@theme/Layout';

const modules = [
  {
    title: 'Module 1: Python AI Integration with ROS 2',
    link: '/docs/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system',
    description: 'Learn ROS 2 fundamentals and Python AI integration for robotics.',
  },
  {
    title: 'Module 2: Motion Control & Locomotion',
    link: '/docs/module-02-motion-control-locomotion/chapter-01-robot-kinematics-dynamics',
    description: 'Master robot kinematics, control theory, and bipedal locomotion.',
  },
  {
    title: 'Module 3: Perception & Sensing',
    link: '/docs/module-03-perception-sensing/chapter-01-computer-vision-fundamentals',
    description: 'Explore computer vision, sensor types, and sensor fusion techniques.',
  },
  {
    title: 'Module 4: Vision-Language-Action (VLA) Systems',
    link: '/docs/module-04-vision-language-action/chapter-01-intro-vla',
    description: 'Discover VLA systems, voice-to-action pipelines, and cognitive planning.',
  },
];

function ModuleCard({ title, link, description }) {
  return (
    <div style={{
      border: '1px solid #e9ecef',
      borderRadius: '12px',
      padding: '24px',
      marginBottom: '16px',
      backgroundColor: '#fff',
      transition: 'box-shadow 0.2s ease, transform 0.2s ease',
      cursor: 'pointer',
    }}
    onMouseEnter={(e) => {
      e.currentTarget.style.boxShadow = '0 4px 12px rgba(13, 115, 119, 0.15)';
      e.currentTarget.style.transform = 'translateY(-2px)';
    }}
    onMouseLeave={(e) => {
      e.currentTarget.style.boxShadow = 'none';
      e.currentTarget.style.transform = 'translateY(0)';
    }}
    >
      <Link to={link} style={{ textDecoration: 'none', color: 'inherit' }}>
        <h3 style={{
          margin: '0 0 8px 0',
          color: '#0d7377',
          fontSize: '18px',
          fontWeight: 600,
        }}>
          {title}
        </h3>
        <p style={{
          margin: 0,
          color: '#4a5568',
          fontSize: '14px',
          lineHeight: 1.6,
        }}>
          {description}
        </p>
      </Link>
    </div>
  );
}

export default function Home() {
  return (
    <Layout
      title="Physical AI & Humanoid Robotics"
      description="A spec-driven course on AI-powered robotics"
    >
      <main style={{
        maxWidth: '800px',
        margin: '0 auto',
        padding: '60px 24px',
      }}>
        {/* Hero Section */}
        <div style={{ textAlign: 'center', marginBottom: '60px' }}>
          <h1 style={{
            fontSize: '42px',
            fontWeight: 700,
            color: '#1a1a2e',
            marginBottom: '16px',
            letterSpacing: '-0.02em',
          }}>
            Physical AI & Humanoid Robotics
          </h1>
          <p style={{
            fontSize: '20px',
            color: '#4a5568',
            marginBottom: '32px',
            lineHeight: 1.6,
          }}>
            A comprehensive course on building AI-powered robotic systems
          </p>
          <Link
            to="/docs/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system"
            style={{
              display: 'inline-block',
              backgroundColor: '#0d7377',
              color: '#fff',
              padding: '14px 32px',
              borderRadius: '8px',
              fontSize: '16px',
              fontWeight: 600,
              textDecoration: 'none',
              transition: 'background-color 0.2s ease',
            }}
            onMouseEnter={(e) => e.target.style.backgroundColor = '#095456'}
            onMouseLeave={(e) => e.target.style.backgroundColor = '#0d7377'}
          >
            Start Learning
          </Link>
        </div>

        {/* Modules Section */}
        <div>
          <h2 style={{
            fontSize: '28px',
            fontWeight: 600,
            color: '#1a1a2e',
            marginBottom: '24px',
            textAlign: 'center',
          }}>
            Course Modules
          </h2>
          <div>
            {modules.map((module, idx) => (
              <ModuleCard key={idx} {...module} />
            ))}
          </div>
        </div>

        {/* Info Section */}
        <div style={{
          marginTop: '60px',
          padding: '32px',
          backgroundColor: '#f8f9fa',
          borderRadius: '12px',
          textAlign: 'center',
        }}>
          <h3 style={{
            color: '#1a1a2e',
            marginBottom: '12px',
            fontSize: '20px',
          }}>
            Need Help?
          </h3>
          <p style={{
            color: '#4a5568',
            margin: 0,
            fontSize: '15px',
            lineHeight: 1.6,
          }}>
            Use the AI Assistant in the bottom-right corner to ask questions about the course content.
          </p>
        </div>
      </main>
    </Layout>
  );
}
