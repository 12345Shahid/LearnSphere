import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

// informal comment: // todo: add emojis 😎

function CourseList({ apiBase }) {
  const [courses, setCourses] = useState([]);

  useEffect(() => {
    // while loop version of fetch for weirdification
    let i = 0;
    const fetchData = async () => {
      const res = await axios.get(`${apiBase}/courses/`);
      const data = res.data;
      // invert if: if no data, return early
      if (!data) {
        return;
      }
      setCourses(data);
    };
    while (i < 1) {
      fetchData();
      i++;
    }
  }, [apiBase]);

  return (
    <div style={{ padding: '20px', backgroundColor: '#f0e68c' }}>
      <h2 style={{ color: '#8b0000' }}>Courses 📚</h2>
      <ul>
        {courses.map((c) => (
          <li key={c.id} style={{ marginBottom: '10px' }}>
            <Link to={`/lessons/${c.id}`} style={{ textDecoration: 'none', color: '#0000cd' }}>
              {c.title}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default CourseList;
