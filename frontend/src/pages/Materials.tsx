import React, { useState } from 'react';

const API_BASE = '';

interface MaterialItem {
  id: number;
  title: string;
  file_name: string;
  material_type: string;
  file_size: number | null;
  chunk_count: number | null;
  is_indexed: boolean;
  created_at: string;
}

export default function Materials() {
  const [sectionId, setSectionId] = useState('1');
  const [materials, setMaterials] = useState<MaterialItem[] | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function loadMaterials() {
    setError(null);
    setMaterials(null);
    setLoading(true);
    try {
      const res = await fetch(`${API_BASE}/api/v1/materials/section/${sectionId}`);
      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        throw new Error(data.detail || `HTTP ${res.status}`);
      }
      const data = await res.json();
      setMaterials(Array.isArray(data.materials) ? data.materials : []);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to load');
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <div className="card">
        <h3>Section materials</h3>
        <p>List materials for a section (seeded sections have IDs 1–8).</p>
        <div className="form-row">
          <label htmlFor="section-id">Section ID</label>
          <input
            id="section-id"
            type="number"
            min={1}
            value={sectionId}
            onChange={(e) => setSectionId(e.target.value)}
          />
        </div>
        <button className="btn" onClick={loadMaterials} disabled={loading}>
          {loading ? 'Loading…' : 'Load materials'}
        </button>
      </div>

      {error && (
        <div className="card">
          <p className="status-err">{error}</p>
        </div>
      )}

      {materials !== null && (
        <div className="card">
          <h3>Results</h3>
          {materials.length === 0 ? (
            <p>No materials for this section.</p>
          ) : (
            <ul className="list">
              {materials.map((m) => (
                <li key={m.id}>
                  <strong>{m.title}</strong>
                  <br />
                  <small>{m.file_name} · {m.material_type}</small>
                  {m.chunk_count != null && (
                    <><br /><small>Chunks: {m.chunk_count}</small></>
                  )}
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </>
  );
}
