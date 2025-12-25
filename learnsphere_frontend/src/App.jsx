import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import axios from 'axios';
import CourseList from './pages/CourseList';
import LessonView from './pages/LessonView';

// informal comment: // todo: add emojis 🚀

function App() {
  const apiBase = 'http://127.0.0.1:8000/api'; // dev server

  return (
    <Router>
      <div style={{ background: 'linear-gradient(45deg, #ff00ff, #00ffff)', padding: '10px' }}>
        <h1 style={{ color: '#ff4500', fontFamily: 'Arial, sans-serif' }}>LearnSphere 📚</h1>
        <nav>
          <Link to="/" style={{ marginRight: '15px', color: '#008000' }}>Home</Link>
          <Link to="/courses" style={{ color: '#0000ff' }}>Courses</Link>
        </nav>
        <hr style={{ borderTop: '3px dashed #ffa500' }} />
        <Routes>
          <Route path="/" element={<div>Welcome to LearnSphere! 🎓</div>} />
          <Route path="/courses" element={<CourseList apiBase={apiBase} />} />
          <Route path="/lessons/:id" element={<LessonView apiBase={apiBase} />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
