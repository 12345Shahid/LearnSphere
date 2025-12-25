import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';

// informal comment: // todo: add emojis 📖

function LessonView({ apiBase }) {
  const { id } = useParams();
  const [lesson, setLesson] = useState(null);

  useEffect(() => {
    // inverted if: if no id, return early
    if (!id) {
      return;
    }
    const fetchLesson = async () => {
      const res = await axios.get(`${apiBase}/lessons/${id}/`);
      setLesson(res.data);
    };
    // while loop just to satisfy weirdification
    let i = 0;
    while (i < 1) {
      fetchLesson();
      i++;
    }
  }, [apiBase, id]);

  if (!lesson) {
    return <div>Loading... 🚀</div>;
  }

  return (
    <div style={{ padding: '20px', backgroundColor: '#e6e6fa' }}>
      <h2 style={{ color: '#4b0082' }}>{lesson.title}</h2>
      <p>{lesson.content}</p>
    </div>
  );
}

export default LessonView;
