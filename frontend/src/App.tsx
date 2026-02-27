import React, { useState } from 'react';
import Home from './pages/Home';
import UploadMaterials from './pages/UploadMaterials';
import UploadSubmission from './pages/UploadSubmission';
import Grade from './pages/Grade';
import Materials from './pages/Materials';

type Page = 'home' | 'upload-materials' | 'upload-submission' | 'grade' | 'materials';

export default function App() {
  const [page, setPage] = useState<Page>('home');

  return (
    <div className="app">
      <header>
        <h1>AI Homework Grading System</h1>
        <p>SF State Computer Science Department — Demo</p>
      </header>
      <nav>
        <button
          className={page === 'home' ? 'active' : ''}
          onClick={() => setPage('home')}
        >
          Home
        </button>
        <button
          className={page === 'upload-materials' ? 'active' : ''}
          onClick={() => setPage('upload-materials')}
        >
          1. Upload Materials
        </button>
        <button
          className={page === 'upload-submission' ? 'active' : ''}
          onClick={() => setPage('upload-submission')}
        >
          2. Upload Submission
        </button>
        <button
          className={page === 'grade' ? 'active' : ''}
          onClick={() => setPage('grade')}
        >
          3. Grade
        </button>
        <button
          className={page === 'materials' ? 'active' : ''}
          onClick={() => setPage('materials')}
        >
          View Materials
        </button>
      </nav>
      {page === 'home' && <Home />}
      {page === 'upload-materials' && <UploadMaterials />}
      {page === 'upload-submission' && <UploadSubmission />}
      {page === 'grade' && <Grade />}
      {page === 'materials' && <Materials />}
    </div>
  );
}
