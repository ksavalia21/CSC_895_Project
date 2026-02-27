import React, { useEffect, useState } from 'react';
import {
  fetchAssignments,
  fetchStudents,
  uploadSubmission,
  AssignmentOption,
  StudentOption,
} from '../api';

export default function UploadSubmission() {
  const [assignments, setAssignments] = useState<AssignmentOption[]>([]);
  const [students, setStudents] = useState<StudentOption[]>([]);
  const [assignmentId, setAssignmentId] = useState('');
  const [studentId, setStudentId] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    Promise.all([fetchAssignments(), fetchStudents()])
      .then(([aList, sList]) => {
        if (!cancelled) {
          setAssignments(aList);
          setStudents(sList);
          if (aList.length && !assignmentId) setAssignmentId(String(aList[0].id));
          if (sList.length && !studentId) setStudentId(String(sList[0].id));
        }
      })
      .catch((e) => !cancelled && setError(e.message));
    return () => { cancelled = true; };
  }, []);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    setSuccess(null);
    if (!file || !assignmentId || !studentId) {
      setError('Please select assignment, student, and a PDF file.');
      return;
    }
    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('Only PDF files are supported.');
      return;
    }
    setLoading(true);
    try {
      const result = await uploadSubmission(
        Number(assignmentId),
        Number(studentId),
        file
      );
      setSuccess(
        result.submission?.id
          ? `Submission #${result.submission.id} uploaded. You can grade it in the "Grade" tab.`
          : 'Submission uploaded successfully.'
      );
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
        <h3>2. Upload homework submission (Student)</h3>
        <p>Submit a PDF for an assignment. Student must be enrolled in the section.</p>
        <form onSubmit={handleSubmit}>
          <div className="form-row">
            <label htmlFor="assignment">Assignment</label>
            <select
              id="assignment"
              value={assignmentId}
              onChange={(e) => setAssignmentId(e.target.value)}
              required
            >
              <option value="">Select assignment</option>
              {assignments.map((a) => (
                <option key={a.id} value={a.id}>
                  {a.title} ({a.section_code})
                </option>
              ))}
            </select>
          </div>
          <div className="form-row">
            <label htmlFor="student">Student</label>
            <select
              id="student"
              value={studentId}
              onChange={(e) => setStudentId(e.target.value)}
              required
            >
              <option value="">Select student</option>
              {students.map((s) => (
                <option key={s.id} value={s.id}>
                  {s.full_name} ({s.email})
                </option>
              ))}
            </select>
          </div>
          <div className="form-row">
            <label htmlFor="subfile">PDF file</label>
            <input
              id="subfile"
              type="file"
              accept=".pdf"
              onChange={(e) => setFile(e.target.files?.[0] ?? null)}
              required
            />
          </div>
          {error && <p className="status-err">{error}</p>}
          {success && <p className="status-ok">{success}</p>}
          <button type="submit" className="btn" disabled={loading}>
            {loading ? 'Uploading…' : 'Upload submission'}
          </button>
        </form>
      </div>
    </>
  );
}
