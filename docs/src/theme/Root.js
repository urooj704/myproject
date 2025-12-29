import React from 'react';

// Lazy load Chatbot to prevent blocking page render
const Chatbot = React.lazy(() => import('@site/src/components/Chatbot'));

export default function Root({ children }) {
  return (
    <>
      {children}
      <React.Suspense fallback={null}>
        <Chatbot />
      </React.Suspense>
    </>
  );
}
