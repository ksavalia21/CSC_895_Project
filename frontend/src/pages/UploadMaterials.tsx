import React, { useEffect, useState } from 'react';
import {
  fetchSections,
  uploadMaterial,
  SectionOption,
} from '../api';

export default function UploadMaterials() {
  const [sections, setSections] = useState<SectionOption[]>([]);
  const [sectionId, setSectionId] = useState('');
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    fetchSections()
      .then((list) => {
        if (!cancelled) {
          setSections(list);
          if (list.length && !sectionId) setSectionId(String(list[0].id));
        }
      })
      .catch((e) => !cancelled && setError(e.message));
    return () => { cancelled = true; };
  }, []);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    setSuccess(null);
    if (!file || !sectionId.trim() || !title.trim()) {
      setError('Please select section, enter title, and choose a PDF file.');
      return;
    }
    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('Only PDF files are supported.');
      return;
    }
    setLoading(true);
    try {
      await uploadMaterial(
        Number(sectionId),
        title.trim(),
        file,
        description.trim() || undefined
      );
      setSuccess(`Material "${title}" uploaded and indexed successfully.`);
      setTitle('');
      setDescription('');
      setFile(null);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Upload failed');
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <div className="card">
        <h3>1. Upload course materials (Professor)</h3>
        <p>Upload a PDF for a section. It will be chunked and indexed for RAG grading.</p>
        <form onSubmit={handleSubmit}>
          <div className="form-row">
            <label htmlFor="section">Section</label>
            <select
              id="section"
              value={sectionId}
              onChange={(e) => setSectionId(e.target.value)}
              required
            >
              <option value="">Select section</option>
              {sections.map((s) => (
                <option key={s.id} value={s.id}>
                  {s.section_code} — {s.course_name}
                </option>
              ))}
            </select>
          </div>
          <div className="form-row">
            <label htmlFor="title">Title</label>
            <input
              id="title"
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="e.g. Week 1 Notes"
              required
            />
          </div>
          <div className="form-row">
            <label htmlFor="description">Description (optional)</label>
            <input
              id="description"
              type="text"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="Brief description"
            />
          </div>
          <div className="form-row">
            <label htmlFor="file">PDF file</label>
            <input
              id="file"
              type="file"
              accept=".pdf"
              onChange={(e) => setFile(e.target.files?.[0] ?? null)}
              required
            />
          </div>
          {error && <p className="status-err">{error}</p>}
          {success && <p className="status-ok">{success}</p>}
          <button type="submit" className="btn" disabled={loading}>
            {loading ? 'Uploading…' : 'Upload material'}
          </button>
        </form>
      </div>
    </>
  );
}
