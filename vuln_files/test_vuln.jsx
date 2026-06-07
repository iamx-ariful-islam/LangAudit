import React from 'react';

function MyComponent({ userContent, secretToken }) {
  // Hardcoded Secret
  const apiKey = "AIzaSyA1234567890-VulnerableKey";

  return (
    <div>
      {/* Cross-Site Scripting (XSS) Vulnerability */}
      <div dangerouslySetInnerHTML={{ __html: userContent }} />
    </div>
  );
}
