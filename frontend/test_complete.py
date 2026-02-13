"""
Complete Testing UI - Upload Materials, Submit Homework, Grade Submissions
"""

import streamlit as st
import requests
import json
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:8000/api/v1"

st.set_page_config(
    page_title="AI Grading System Test",
    page_icon="🎓",
    layout="wide"
)

# Helper functions
def load_sections_from_db():
    """Load sections directly from database."""
    try:
        import psycopg2
        conn = psycopg2.connect(
            dbname="homework_grading_system",
            user="keyursavalia",
            password="",
            host="localhost"
        )
        cur = conn.cursor()
        cur.execute("""
            SELECT s.id, s.section_number, c.course_code, c.course_name, 
                   f.first_name, f.last_name, s.semester, s.year
            FROM sections s
            JOIN courses c ON s.course_id = c.id
            JOIN faculty f ON s.faculty_id = f.id
            WHERE s.is_active = true
            ORDER BY c.course_code, s.section_number
        """)
        sections = cur.fetchall()
        cur.close()
        conn.close()
        
        return [
            {
                "id": s[0],
                "display": f"{s[2]}-{s[1]} ({s[4]} {s[5]}, {s[6]} {s[7]})",
                "code": f"{s[2]}-{s[1]}",
            }
            for s in sections
        ]
    except Exception as e:
        st.error(f"Database error: {str(e)}")
        return []

def load_students_from_db():
    """Load students directly from database."""
    try:
        import psycopg2
        conn = psycopg2.connect(
            dbname="homework_grading_system",
            user="keyursavalia",
            password="",
            host="localhost"
        )
        cur = conn.cursor()
        cur.execute("""
            SELECT id, first_name, last_name, sfsu_id
            FROM students
            WHERE is_active = true
            ORDER BY first_name, last_name
        """)
        students = cur.fetchall()
        cur.close()
        conn.close()
        
        return [
            {
                "id": s[0],
                "display": f"{s[1]} {s[2]} ({s[3]})",
            }
            for s in students
        ]
    except Exception as e:
        st.error(f"Database error: {str(e)}")
        return []

def load_assignments_from_db():
    """Load assignments directly from database."""
    try:
        import psycopg2
        conn = psycopg2.connect(
            dbname="homework_grading_system",
            user="keyursavalia",
            password="",
            host="localhost"
        )
        cur = conn.cursor()
        cur.execute("""
            SELECT a.id, a.title, a.section_id, c.course_code, s.section_number
            FROM assignments a
            JOIN sections s ON a.section_id = s.id
            JOIN courses c ON s.course_id = c.id
            WHERE a.is_active = true
            ORDER BY a.id
        """)
        assignments = cur.fetchall()
        cur.close()
        conn.close()
        
        return [
            {
                "id": a[0],
                "display": f"{a[1]} ({a[3]}-{a[4]})",
                "section_id": a[2]
            }
            for a in assignments
        ]
    except Exception as e:
        st.error(f"Database error: {str(e)}")
        return []

# Load data
sections_list = load_sections_from_db()
students_list = load_students_from_db()
assignments_list = load_assignments_from_db()

# Header
st.title("🎓 AI Homework Grading System - Complete Test")
st.markdown("Upload materials → Submit homework → Grade with AI")
st.markdown("---")

# Check if data exists
if not sections_list:
    st.error("⚠️ No sections found! Run: `python3 scripts/seed_realistic_data.py`")
    st.stop()

# Sidebar
with st.sidebar:
    st.header("📊 System Status")
    
    # Check backend
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            st.success("✅ Backend Online")
        else:
            st.error("❌ Backend Error")
    except:
        st.error("❌ Backend Offline")
    
    st.markdown("---")
    
    st.subheader("Database Stats")
    st.metric("Sections", len(sections_list))
    st.metric("Students", len(students_list))
    st.metric("Assignments", len(assignments_list))

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📚 Upload Materials",
    "✍️ Submit Homework",
    "🎯 Grade Submissions",
    "📊 View Results"
])

# =============================================================================
# TAB 1: Upload Materials
# =============================================================================
with tab1:
    st.header("📚 Upload Course Materials (Professor)")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        section_options = {s["display"]: s["id"] for s in sections_list}
        selected_section = st.selectbox("Select Section", list(section_options.keys()), key="mat_section")
        section_id = section_options[selected_section]
        
        material_title = st.text_input("Material Title", value="Lecture Notes")
        material_desc = st.text_area("Description", value="")
        material_type = st.selectbox("Type", ["textbook", "notes", "slides", "pdf"])
        
        uploaded_file = st.file_uploader("Choose PDF", type=['pdf'], key="material")
        
        if st.button("📤 Upload Material", type="primary", use_container_width=True):
            if uploaded_file:
                with st.spinner("Processing PDF and generating embeddings..."):
                    try:
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                        data = {
                            "section_id": section_id,
                            "title": material_title,
                            "description": material_desc,
                            "material_type": material_type
                        }
                        
                        response = requests.post(f"{API_BASE_URL}/materials/upload", files=files, data=data, timeout=60)
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.success("✅ Material indexed successfully!")
                            
                            stats = result['material']['statistics']
                            c1, c2, c3 = st.columns(3)
                            with c1:
                                st.metric("Pages", stats['num_pages'])
                            with c2:
                                st.metric("Chunks", stats['num_chunks'])
                            with c3:
                                st.metric("Collection", result['material']['vector_store_collection'])
                        else:
                            st.error(f"❌ {response.json().get('detail', 'Error')}")
                    except Exception as e:
                        st.error(f"❌ {str(e)}")
            else:
                st.warning("Please select a PDF file")
    
    with col2:
        st.info(f"**Section:** {selected_section}\n**ID:** {section_id}")
        
        if st.button("📋 View Materials"):
            try:
                response = requests.get(f"{API_BASE_URL}/materials/section/{section_id}")
                if response.status_code == 200:
                    data = response.json()
                    st.write(f"**Total:** {data['total_materials']}")
                    for mat in data['materials']:
                        st.write(f"• {mat['title']} ({mat['chunk_count']} chunks)")
            except Exception as e:
                st.error(str(e))

# =============================================================================
# TAB 2: Submit Homework
# =============================================================================
with tab2:
    st.header("✍️ Submit Homework (Student)")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        student_options = {s["display"]: s["id"] for s in students_list}
        selected_student = st.selectbox("Select Student", list(student_options.keys()), key="sub_student")
        student_id = student_options[selected_student]
        
        assignment_options = {a["display"]: a["id"] for a in assignments_list}
        selected_assignment = st.selectbox("Select Assignment", list(assignment_options.keys()), key="sub_assign")
        assignment_id = assignment_options[selected_assignment]
        
        submission_text = st.text_area("Comments (optional)", value="")
        
        uploaded_submission = st.file_uploader("Choose PDF", type=['pdf'], key="submission")
        
        if st.button("📤 Submit Homework", type="primary", use_container_width=True):
            if uploaded_submission:
                with st.spinner("Uploading submission..."):
                    try:
                        files = {"file": (uploaded_submission.name, uploaded_submission.getvalue(), "application/pdf")}
                        data = {
                            "assignment_id": assignment_id,
                            "student_id": student_id,
                            "submission_text": submission_text
                        }
                        
                        response = requests.post(f"{API_BASE_URL}/submissions/upload", files=files, data=data, timeout=60)
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.success("✅ Homework submitted!")
                            st.json(result['submission'])
                        else:
                            st.error(f"❌ {response.json().get('detail', 'Error')}")
                    except Exception as e:
                        st.error(f"❌ {str(e)}")
            else:
                st.warning("Please select a PDF file")
    
    with col2:
        st.info(f"**Student:** {selected_student}\n**ID:** {student_id}")
        
        if st.button("📋 My Submissions"):
            try:
                response = requests.get(f"{API_BASE_URL}/submissions/assignment/{assignment_id}")
                if response.status_code == 200:
                    data = response.json()
                    for sub in data['submissions']:
                        if sub['student_id'] == student_id:
                            st.write(f"**Attempt #{sub['attempt_number']}:** {sub['status']}")
            except:
                pass

# =============================================================================
# TAB 3: Grade Submissions
# =============================================================================
with tab3:
    st.header("🎯 Grade Submissions with AI")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        # Select assignment to grade
        assignment_options_grade = {a["display"]: a["id"] for a in assignments_list}
        selected_assignment_grade = st.selectbox(
            "Select Assignment",
            list(assignment_options_grade.keys()),
            key="grade_assign"
        )
        assignment_id_grade = assignment_options_grade[selected_assignment_grade]
        
        # Get submissions for this assignment
        try:
            response = requests.get(f"{API_BASE_URL}/submissions/assignment/{assignment_id_grade}")
            if response.status_code == 200:
                data = response.json()
                submissions = data['submissions']
                
                if submissions:
                    submission_options = {
                        f"Student {s['student_id']} - Attempt #{s['attempt_number']} ({s['status']})": s['id']
                        for s in submissions
                    }
                    
                    selected_submission = st.selectbox(
                        "Select Submission to Grade",
                        list(submission_options.keys()),
                        key="grade_sub"
                    )
                    submission_id_grade = submission_options[selected_submission]
                    
                    use_rag = st.checkbox("Use RAG (Course Materials)", value=True, help="Retrieve context from uploaded materials")
                    
                    custom_instructions = st.text_area(
                        "Additional Instructions (optional)",
                        value="",
                        help="Custom grading instructions to add"
                    )
                    
                    if st.button("🎯 Grade with AI", type="primary", use_container_width=True):
                        with st.spinner("Grading with AI... This may take 10-30 seconds..."):
                            try:
                                request_data = {
                                    "submission_id": submission_id_grade,
                                    "use_rag": use_rag,
                                    "custom_instructions": custom_instructions if custom_instructions else None
                                }
                                
                                response = requests.post(
                                    f"{API_BASE_URL}/grading/grade",
                                    json=request_data,
                                    timeout=120  # 2 minutes for grading
                                )
                                
                                if response.status_code == 200:
                                    result = response.json()['result']
                                    
                                    st.success("✅ Grading Complete!")
                                    st.balloons()
                                    
                                    # Display grade
                                    col_a, col_b, col_c = st.columns(3)
                                    with col_a:
                                        st.metric("Score", f"{result['score']}/{result['max_score']}")
                                    with col_b:
                                        st.metric("Percentage", f"{result['percentage']:.1f}%")
                                    with col_c:
                                        st.metric("Letter Grade", result['letter_grade'])
                                    
                                    # Display feedback
                                    with st.expander("📝 Summary", expanded=True):
                                        st.write(result['summary'])
                                    
                                    with st.expander("💪 Strengths"):
                                        st.write(result['strengths'])
                                    
                                    with st.expander("📉 Weaknesses"):
                                        st.write(result['weaknesses'])
                                    
                                    with st.expander("💡 Suggestions"):
                                        st.write(result['suggestions'])
                                    
                                    # Context info
                                    st.info(f"📚 Used {result['context_used']} context chunks | Rubric: {'✅' if result['rubric_used'] else '❌'}")
                                else:
                                    st.error(f"❌ {response.json().get('detail', 'Error')}")
                            except Exception as e:
                                st.error(f"❌ {str(e)}")
                else:
                    st.info("No submissions yet. Submit homework first!")
        except:
            st.error("Error loading submissions")
    
    with col2:
        st.info("**Grading Process:**\n\n1. Retrieve relevant materials (RAG)\n2. Apply rubric criteria\n3. AI analyzes submission\n4. Generate grade & feedback")

# =============================================================================
# TAB 4: View Results
# =============================================================================
with tab4:
    st.header("📊 View Grading Results")
    
    # Select assignment
    assignment_options_view = {a["display"]: a["id"] for a in assignments_list}
    selected_assignment_view = st.selectbox(
        "Select Assignment",
        list(assignment_options_view.keys()),
        key="view_assign"
    )
    assignment_id_view = assignment_options_view[selected_assignment_view]
    
    if st.button("📋 Load Results", type="primary"):
        try:
            response = requests.get(f"{API_BASE_URL}/submissions/assignment/{assignment_id_view}")
            if response.status_code == 200:
                data = response.json()
                submissions = data['submissions']
                
                if submissions:
                    st.success(f"Found {len(submissions)} submissions")
                    
                    for sub in submissions:
                        with st.expander(f"Student {sub['student_id']} - {sub['status']}", expanded=(sub['status'] == 'graded')):
                            col_a, col_b = st.columns([2, 3])
                            
                            with col_a:
                                st.write(f"**ID:** {sub['id']}")
                                st.write(f"**Attempt:** #{sub['attempt_number']}")
                                st.write(f"**Status:** {sub['status']}")
                                st.write(f"**File:** {sub.get('file_name', 'N/A')}")
                            
                            with col_b:
                                # Check if graded
                                if sub['status'] == 'graded':
                                    try:
                                        grade_response = requests.get(f"{API_BASE_URL}/grading/grade/{sub['id']}")
                                        if grade_response.status_code == 200:
                                            grade = grade_response.json()
                                            
                                            st.write(f"**Score:** {grade['score']}/{grade['max_score']} ({grade['percentage']:.1f}%)")
                                            st.write(f"**Letter Grade:** {grade['letter_grade']}")
                                            st.write(f"**Summary:** {grade['summary'][:200]}...")
                                        else:
                                            st.write("Grade data not available")
                                    except:
                                        st.write("Error loading grade")
                                else:
                                    st.info("Not graded yet")
                else:
                    st.info("No submissions yet")
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("🎓 AI Homework Grading System | Backend: http://localhost:8000")
