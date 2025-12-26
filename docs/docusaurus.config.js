// @ts-check
// Docusaurus config for Physical AI & Humanoid Robotics course

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'A spec-driven course on AI-powered robotics',
  favicon: 'img/favicon.ico',
  url: 'https://hackathonbookss.vercel.app',
  baseUrl: '/',
  organizationName: 'your-org',
  projectName: 'book',
  onBrokenLinks: 'warn',
  onBrokenMarkdownLinks: 'warn',
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },
  presets: [
    [
      'classic',
      {
        docs: {
          path: 'modules',
          routeBasePath: 'docs',
          sidebarPath: './sidebar.js',
          editUrl: 'https://github.com/your-org/book/tree/main/',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      },
    ],
  ],
  themeConfig: {
    // Replace with your project's social card
    // image: 'img/docusaurus-social-card.jpg',
    navbar: {
      title: 'Physical AI & Robotics',
      logo: {
        alt: 'Physical AI Logo',
        src: 'img/chatbot-icon.svg',
      },
      items: [
        {
          to: '/docs/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system',
          label: 'Start Learning',
          position: 'left',
        },
        {
          to: '/',
          label: 'Home',
          position: 'left',
        },
        {
          href: 'https://github.com/your-org/book',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      copyright: `Copyright © ${new Date().getFullYear()} Physical AI & Humanoid Robotics Course. Built with Docusaurus.`,
    },
    prism: {
      theme: require('prism-react-renderer').themes.github.dark,
      darkTheme: require('prism-react-renderer').themes.github.dark,
    },
  },
};

module.exports = config;
