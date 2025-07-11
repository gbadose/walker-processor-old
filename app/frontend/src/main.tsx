import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'      // ← **this** is what tells Vite to bundle your Tailwind CSS

ReactDOM.createRoot(document.getElementById('root')!).render(<App />)
