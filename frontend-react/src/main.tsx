import React from 'react';
import { createRoot } from 'react-dom/client';
import '@xyflow/react/dist/style.css';
import { OmniGraph } from './components/OmniGraph';

createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <div style={{ width: '100vw', height: '100vh' }}>
      <OmniGraph />
    </div>
  </React.StrictMode>,
);
