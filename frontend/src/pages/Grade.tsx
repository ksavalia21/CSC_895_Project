import React, { useState } from 'react';
import {
  fetchAssignments,
  fetchSubmissionsForAssignment,
  gradeSubmission,
  AssignmentOption,
  SubmissionOption,
  GradeResult,
} from '../api';

export default function Grade() {
  const [assignments, setAssignments] = useState<AssignmentOption[]>([]);
  const [assignmentId, setAssignmentId] = useState('');
  const [assignmentTitle, setAssignmentTitle] = useState('');
  const [submissions, setSubmissions] = useState<SubmissionOption[]>([]);
  const [loadingList, setLoadingList] = useState(false);
  const [gradingSubmissionId, setGradingSubmissionId] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [gradeResult, setGradeResult] = useState<GradeResult | null>(null);

  React.useEffect(() => {
    fetchAssignments().then(setAssignments).catch(() => setAssignments([]));
  }, []);

  async function loadSubmissions() {
    if (!assignmentId) return;
    setError(null);
    setGradeResult(null);
    setLoadingList(true);
    try {
      const { assignment_title, submissions: list } =
        await fetchSubmissionsForAssignment(Number(assignmentId));
      setAssignmentTitle(assignment_title);
      setSubmissions(list);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to load submissions');
      setSubmissions([]);
    } finally {
      setLoadingList(false);
    }
  }

  async function handleGrade(submissionId: number) {
    setError(null);
    setGradeResult(null);
    setGradingSubmissionId(submissionId);
    try {
      const result = await gradeSubmission(submissionId, true);
      setGradeResult(result);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Grading failed');
    } finally {
      setGradingSubmissionId(null);
    }
  }

  return (
    <>
      <div className="card">
        <h3>3. Grade submission with AI</h3>
        <p>
          Select an assignment to see submissions, then click &quot;Grade with AI&quot; to run the
          grading pipeline (RAG + rubric + Gemini).
        </p>
        <div className="form-row">
          <label htmlFor="grade-assignment">Assignment</label>
          <select
            id="grade-assignment"
            value={assignmentId}
            onChange={(e) => {
              setAssignmentId(e.target.value);
              setSubmissions([]);
              setGradeResult(null);
            }}
          >
            <option value="">Select assignment</option>
            {assignments.map((a) => (
              <option key={a.id} value={a.id}>
                {a.title} ({a.section_code})
              </option>
            ))}
          </select>
        </div>
        <button
          type="button"
          className="btn"
          onClick={loadSubmissions}
          disabled={!assignmentId || loadingList}
        >
          {loadingList ? 'Loading…' : 'Load submissions'}
        </button>
      </div>

      {error && (
        <div className="card">
          <p className="status-err">{error}</p>
        </div>
      )}

      {submissions.length > 0 && (
        <div className="card">
          <h3>Submissions — {assignmentTitle}</h3>
          <ul className="list">
            {submissions.map((s) => (
              <li key={s.id}>
                <span>
                  Submission #{s.id} — Student {s.student_id}
                  {s.file_name && ` · ${s.file_name}`} · {s.status}
                </span>
                <button
                  type="button"
                  className="btn"
                  style={{ marginLeft: '0.5rem' }}
                  onClick={() => handleGrade(s.id)}
                  disabled={gradingSubmissionId !== null}
                >
                  {gradingSubmissionId === s.id ? 'Grading…' : 'Grade with AI'}
                </button>
              </li>
            ))}
          </ul>
        </div>
      )}

      {gradeResult && gradeResult.success && (
        <div className="card grade-result">
          <h3>Grade result</h3>
          <p>
            <strong>Score:</strong> {gradeResult.score} / {gradeResult.max_score}
            {gradeResult.percentage != null && ` (${gradeResult.percentage}%)`}
            {gradeResult.letter_grade && ` — ${gradeResult.letter_grade}`}
          </p>
          {gradeResult.summary && (
            <p>
              <strong>Summary:</strong> {gradeResult.summary}
            </p>
          )}
          {gradeResult.strengths && (
            <p>
              <strong>Strengths:</strong> {gradeResult.strengths}
            </p>
          )}
          {gradeResult.weaknesses && (
            <p>
              <strong>Weaknesses:</strong> {gradeResult.weaknesses}
            </p>
          )}
          {gradeResult.suggestions && (
            <p>
              <strong>Suggestions:</strong> {gradeResult.suggestions}
            </p>
          )}
          {gradeResult.context_used != null && (
            <p>
              <small>RAG chunks used: {gradeResult.context_used}. Rubric used: {gradeResult.rubric_used ? 'Yes' : 'No'}</small>
            </p>
          )}
        </div>
      )}
    </>
  );
}
