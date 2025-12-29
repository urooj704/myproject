import React, { useState, useRef, useEffect } from 'react';
import clsx from 'clsx';
import styles from './styles.module.css';

// API configuration - hardcoded for browser compatibility
const API_BASE_URL = 'http://localhost:8000/api/v1';

const initialMessages = [
  {
    type: 'bot',
    text: 'Hello! I\'m your AI Assistant for the Physical AI & Humanoid Robotics course. How can I help you today?',
  },
];

const suggestedPrompts = [
  'What is ROS 2?',
  'How do sensors work?',
  'Explain VLA systems',
  'What is robot kinematics?',
];

export default function Chatbot() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState(initialMessages);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isOpen]);

  const handleSend = async (text = inputValue) => {
    if (!text.trim() || isLoading) return;

    // Add user message
    setMessages((prev) => [...prev, { type: 'user', text: text.trim() }]);
    setInputValue('');
    setIsLoading(true);

    try {
      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: text.trim(),
          max_chunks: 5,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // Format sources for display
      let responseText = data.response;
      if (data.sources && data.sources.length > 0) {
        const sourcesList = data.sources.map((s) => `[${s.module}, ${s.chapter}]`).join(', ');
        responseText += `\n\n*Sources: ${sourcesList}*`;
      }

      setMessages((prev) => [...prev, { type: 'bot', text: responseText }]);
    } catch (error) {
      console.error('Chat API error:', error);
      setMessages((prev) => [
        ...prev,
        {
          type: 'bot',
          text: 'Sorry, I encountered an error. Please make sure the backend server is running at http://localhost:8000. You can start it with: `cd backend && python -m src.main`',
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className={styles.chatbotContainer}>
      {/* Chat button */}
      <button
        className={styles.chatButton}
        onClick={() => setIsOpen(!isOpen)}
        aria-label="Toggle chat"
      >
        {isOpen ? (
          <svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor">
            <path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19z"/>
          </svg>
        ) : (
          <svg viewBox="0 0 64 64" width="32" height="32" fill="currentColor">
            <path d="M8 12C8 8.686 10.686 6 14 6H50C53.314 6 56 8.686 56 12V40C56 43.314 53.314 46 50 46H22L10 54V46H8C8 46 8 45 8 12Z"/>
            <circle cx="24" cy="24" r="5" fill="white"/>
            <circle cx="40" cy="24" r="5" fill="white"/>
            <rect x="22" y="36" width="20" height="3" rx="1.5" fill="white"/>
          </svg>
        )}
      </button>

      {/* Chat window */}
      {isOpen && (
        <div className={styles.chatWindow}>
          <div className={styles.chatHeader}>
            <svg viewBox="0 0 64 64" width="24" height="24" fill="currentColor">
              <path d="M8 12C8 8.686 10.686 6 14 6H50C53.314 6 56 8.686 56 12V40C56 43.314 53.314 46 50 46H22L10 54V46H8C8 46 8 45 8 12Z"/>
              <circle cx="24" cy="24" r="5" fill="white"/>
              <circle cx="40" cy="24" r="5" fill="white"/>
              <rect x="22" y="36" width="20" height="3" rx="1.5" fill="white"/>
            </svg>
            <span>AI Assistant</span>
          </div>

          <div className={styles.chatMessages}>
            {messages.map((msg, index) => (
              <div
                key={index}
                className={clsx(
                  styles.message,
                  msg.type === 'user' ? styles.userMessage : styles.botMessage
                )}
              >
                {msg.text.split('\n').map((line, i) => (
                  <React.Fragment key={i}>
                    {line}
                    {i < msg.text.split('\n').length - 1 && <br />}
                  </React.Fragment>
                ))}
              </div>
            ))}
            {isLoading && (
              <div className={clsx(styles.message, styles.botMessage)}>
                <div className={styles.loadingIndicator}>
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Suggested prompts */}
          <div className={styles.suggestedPrompts}>
            {suggestedPrompts.map((prompt, index) => (
              <button
                key={index}
                className={styles.suggestedPrompt}
                onClick={() => handleSend(prompt)}
                disabled={isLoading}
              >
                {prompt}
              </button>
            ))}
          </div>

          {/* Input area */}
          <div className={styles.inputArea}>
            <input
              type="text"
              className={styles.input}
              placeholder="Ask a question..."
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              disabled={isLoading}
            />
            <button
              className={styles.sendButton}
              onClick={() => handleSend()}
              disabled={!inputValue.trim() || isLoading}
            >
              <svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor">
                <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/>
              </svg>
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
