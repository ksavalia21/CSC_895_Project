/**
 * API client for backend. All requests use relative URLs so dev server proxy applies.
 */

const BASE = '';

export interface SectionOption {
  id: number;
  section_number: string;
  semester: string;
  year: number;
  section_code: string;
  course_code: string | null;
  course_name: string | null;
}

export interface AssignmentOption {
  id: number;
  title: string;
  section_id: number;
  section_code: string | null;
  max_score: number;
  due_date: string | null;
}

export interface StudentOption {
  id: number;
  first_name: string;
  last_name: string;
  full_name: string;
  email: string;
  sfsu_id: string;
}

export async function fetchSections(): Promise<SectionOption[]> {
  const res = await fetch(`${BASE}/api/v1/lists/sections`);
  if (!res.ok) throw new Error(await res.text());
  const data = await res.json();
  return data.sections ?? [];
}

export async function fetchAssignments(): Promise<AssignmentOption[]> {
  const res = await fetch(`${BASE}/api/v1/lists/assignments`);
  if (!res.ok) throw new Error(await res.text());
  const data = await res.json();
  return data.assignments ?? [];
}

export async function fetchStudents(): Promise<StudentOption[]> {
  const res = await fetch(`${BASE}/api/v1/lists/students`);
  if (!res.ok) throw new Error(await res.text());
  const data = await res.json();
  return data.students ?? [];
}

export async function uploadMaterial(
  sectionId: number,
  title: string,
  file: File,
  description?: string
): Promise<{ success: boolean; material?: unknown }> {
  const form = new FormData();
  form.append('section_id', String(sectionId));
  form.append('title', title);
  form.append('file', file);
  form.append('material_type', 'pdf');
  if (description) form.append('description', description);

  const res = await fetch(`${BASE}/api/v1/materials/upload`, {
    method: 'POST',
    body: form,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || res.statusText);
  return data;
}

export interface SubmissionOption {
  id: number;
  student_id: number;
  file_name: string | null;
  submission_date: string;
  attempt_number: number;
  status: string;
}

export async function fetchSubmissionsForAssignment(
  assignmentId: number
): Promise<{ assignment_title: string; submissions: SubmissionOption[] }> {
  const res = await fetch(`${BASE}/api/v1/submissions/assignment/${assignmentId}`);
  if (!res.ok) throw new Error(await res.text());
  const data = await res.json();
  return {
    assignment_title: data.assignment_title ?? '',
    submissions: data.submissions ?? [],
  };
}

export async function uploadSubmission(
  assignmentId: number,
  studentId: number,
  file: File,
  submissionText?: string
): Promise<{ success: boolean; submission?: { id: number } }> {
  const form = new FormData();
  form.append('assignment_id', String(assignmentId));
  form.append('student_id', String(studentId));
  form.append('file', file);
  if (submissionText) form.append('submission_text', submissionText);

  const res = await fetch(`${BASE}/api/v1/submissions/upload`, {
    method: 'POST',
    body: form,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || res.statusText);
  return data;
}

export interface GradeResult {
  success: boolean;
  grade_id?: number;
  submission_id?: number;
  score?: number;
  max_score?: number;
  percentage?: number;
  letter_grade?: string;
  summary?: string;
  strengths?: string;
  weaknesses?: string;
  suggestions?: string;
  context_used?: number;
  rubric_used?: boolean;
}

export async function gradeSubmission(
  submissionId: number,
  useRag?: boolean,
  customInstructions?: string
): Promise<GradeResult> {
  const res = await fetch(`${BASE}/api/v1/grading/grade`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      submission_id: submissionId,
      use_rag: useRag !== false,
      custom_instructions: customInstructions || null,
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || res.statusText);
  return { ...data, ...(data.result || {}) };
}

export async function getGrade(submissionId: number): Promise<{
  score: number;
  max_score: number;
  percentage: number;
  letter_grade: string;
  summary: string;
  strengths: string;
  weaknesses: string;
  suggestions: string;
}> {
  const res = await fetch(`${BASE}/api/v1/grading/grade/${submissionId}`);
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
