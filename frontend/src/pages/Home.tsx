import React, { useEffect, useState } from 'react';

const API_BASE = '';

interface Health {
  status: string;
  version?: string;
  environment?: string;
}

interface ApiRoot {
  message: string;
  endpoints?: Record<string, string>;
}

export default function Home() {
  const [health, setHealth] = useState<Health | null>(null);
  const [apiRoot, setApiRoot] = useState<ApiRoot | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;

    async function fetchStatus() {
      try {
        const [healthRes, apiRes] = await Promise.all([
          fetch(`${API_BASE}/health`),
          fetch(`${API_BASE}/api/v1/`),
        ]);

        if (cancelled) return;

        if (healthRes.ok) {
          const data = await healthRes.json();
          setHealth(data);
        } else {
          setHealth(null);
          setError('Health check failed');
        }

        if (apiRes.ok) {
          const data = await apiRes.json();
          setApiRoot(data);
        } else {
          setApiRoot(null);
        }
      } catch (e) {
        if (!cancelled) {
          setError(e instanceof Error ? e.message : 'Failed to reach API');
          setHealth(null);
          setApiRoot(null);
        }
      }
    }

    fetchStatus();
    return () => { cancelled = true; };
  }, []);

  return (
    <>
      <div className="card">
        <h3>API Status</h3>
        {error && (
          <p className="status-err">
            Backend not reachable. Start it with: <code>cd backend && uvicorn app.main:app --reload</code>
          </p>
        )}
        {!error && health && (
          <p className="status-ok">
            {health.status} {health.version && `(v${health.version})`}
          </p>
        )}
        {!error && !health && <p className="loading">Checking…</p>}
      </div>

      {apiRoot && (
        <div className="card">
          <h3>API Info</h3>
          <p>{apiRoot.message}</p>
          {apiRoot.endpoints && (
            <>
              <p><strong>Endpoints:</strong></p>
              <pre>{JSON.stringify(apiRoot.endpoints, null, 2)}</pre>
            </>
          )}
        </div>
      )}

      <div className="card">
        <h3>Demo workflow</h3>
        <ol style={{ margin: 0, paddingLeft: '1.25rem' }}>
          <li><strong>1. Upload Materials</strong> — Professor uploads a PDF for a section (chunked and indexed for RAG).</li>
          <li><strong>2. Upload Submission</strong> — Student uploads a homework PDF for an assignment.</li>
          <li><strong>3. Grade</strong> — Select an assignment, load submissions, then click &quot;Grade with AI&quot; to run RAG + rubric + Gemini.</li>
          <li><strong>View Materials</strong> — List materials by section ID.</li>
        </ol>
        <p style={{ marginTop: '1rem', marginBottom: 0 }}>
          API docs: <a href="/api/v1/docs" target="_blank" rel="noopener noreferrer">/api/v1/docs</a>
        </p>
      </div>
    </>
  );
}
