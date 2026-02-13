"""
Dynamic Streamlit UI for Testing Document Upload & Processing
Fetches sections, students, and assignments dynamically from API
"""

import streamlit as st
import requests
import json
from pathlib import Path

# Configuration
API_BASE_URL = "http://localhost:8000/api/v1"

st.set_page_config(
    page_title="Document Upload Test",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Document Upload & Processing Test")
st.markdown("---")

# Helper functions
@st.cache_data(ttl=5)
def fetch_sections():
    """Fetch all sections from database."""
    try:
        response = requests.get(f"{API_BASE_URL}/../sections", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []

@st.cache_data(ttl=5)
def fetch_students():
    """Fetch all students from database."""
    try:
        response = requests.get(f"{API_BASE_URL}/../students", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []

@st.cache_data(ttl=5)
def fetch_assignments():
    """Fetch all assignments from database."""
    try:
        response = requests.get(f"{API_BASE_URL}/../assignments", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []

# Quick check if data exists
def check_database_seeded():
    """Check if database has been seeded with data."""
    try:
        # Try to query sections
        import psycopg2
        conn = psycopg2.connect(
            dbname="homework_grading_system",
            user="keyursavalia",
            password="",
            host="localhost"
        )
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM sections")
        count = cur.fetchone()[0]
        cur.close()
        conn.close()
        return count > 0
    except:
        return False

# Load data from database directly (since we don't have section/student API endpoints yet)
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
                "course": s[3]
            }
            for s in sections
        ]
    except Exception as e:
        st.error(f"Database connection error: {str(e)}")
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
            SELECT id, first_name, last_name, email, sfsu_id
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
                "display": f"{s[1]} {s[2]} ({s[4]})",
                "name": f"{s[1]} {s[2]}",
                "email": s[3]
            }
            for s in students
        ]
    except Exception as e:
        st.error(f"Database connection error: {str(e)}")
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
                "title": a[1],
                "section_id": a[2]
            }
            for a in assignments
        ]
    except Exception as e:
        st.error(f"Database connection error: {str(e)}")
        return []

# Load data
sections_list = load_sections_from_db()
students_list = load_students_from_db()
assignments_list = load_assignments_from_db()

# Check if database has data
if not sections_list:
    st.error("⚠️ No sections found in database!")
    st.info("""
    **Run this command to seed the database:**
    
    ```bash
    cd "/Users/keyursavalia/Desktop/CSC 895 Project"
    source venv/bin/activate
    python3 scripts/seed_realistic_data.py
    ```
    """)
    st.stop()

# Sidebar for section selection
with st.sidebar:
    st.header("Configuration")
    
    st.subheader("📚 Select Section")
    if sections_list:
        section_options = {s["display"]: s["id"] for s in sections_list}
        selected_section = st.selectbox(
            "Section",
            options=list(section_options.keys()),
            key="section_select"
        )
        section_id = section_options[selected_section]
        st.success(f"✅ Section ID: {section_id}")
    else:
        st.error("No sections available")
        section_id = None
    
    st.markdown("---")
    
    st.subheader("👤 Select Student")
    if students_list:
        student_options = {s["display"]: s["id"] for s in students_list}
        selected_student = st.selectbox(
            "Student",
            options=list(student_options.keys()),
            key="student_select"
        )
        student_id = student_options[selected_student]
        st.success(f"✅ Student ID: {student_id}")
    else:
        st.error("No students available")
        student_id = None
    
    st.markdown("---")
    
    # Database stats
    st.subheader("📊 Database Stats")
    st.metric("Sections", len(sections_list))
    st.metric("Students", len(students_list))
    st.metric("Assignments", len(assignments_list))

# Main content
tab1, tab2, tab3 = st.tabs(["📚 Upload Material", "✍️ Upload Submission", "📊 View Stats"])

# =============================================================================
# TAB 1: Upload Course Material (Professor)
# =============================================================================
with tab1:
    st.header("📚 Upload Course Material")
    st.markdown("Upload professor's study materials (PDFs) for RAG knowledge base")
    
    if not section_id:
        st.warning("Please ensure database has sections. Run seed script.")
        st.stop()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        material_title = st.text_input("Material Title", value="Test Material")
        material_desc = st.text_area("Description (optional)", value="")
        material_type = st.selectbox("Material Type", ["pdf", "textbook", "notes", "slides"])
        
        uploaded_file = st.file_uploader(
            "Choose PDF file",
            type=['pdf'],
            key="material_upload"
        )
        
        if st.button("Upload Material", type="primary", use_container_width=True):
            if not uploaded_file:
                st.error("Please select a PDF file")
            else:
                with st.spinner("Uploading and processing..."):
                    try:
                        # Prepare form data
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                        data = {
                            "section_id": section_id,
                            "title": material_title,
                            "description": material_desc,
                            "material_type": material_type
                        }
                        
                        # Upload
                        response = requests.post(
                            f"{API_BASE_URL}/materials/upload",
                            files=files,
                            data=data,
                            timeout=60
                        )
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.success("✅ Material uploaded and indexed successfully!")
                            
                            with st.expander("📊 Processing Statistics", expanded=True):
                                stats = result['material']['statistics']
                                col_a, col_b, col_c = st.columns(3)
                                
                                with col_a:
                                    st.metric("Pages", stats['num_pages'])
                                with col_b:
                                    st.metric("Chunks", stats['num_chunks'])
                                with col_c:
                                    st.metric("Characters", f"{stats['total_chars']:,}")
                                
                                st.json(result['material'])
                        else:
                            st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
                    
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    with col2:
        st.info(f"**Section:** {selected_section}\n\n**Section ID:** {section_id}")
        
        if st.button("📋 View Existing Materials"):
            try:
                response = requests.get(f"{API_BASE_URL}/materials/section/{section_id}")
                if response.status_code == 200:
                    data = response.json()
                    st.success(f"Found {data['total_materials']} materials")
                    
                    for mat in data['materials']:
                        with st.expander(f"📄 {mat['title']}"):
                            st.write(f"**File:** {mat['file_name']}")
                            st.write(f"**Type:** {mat['material_type']}")
                            st.write(f"**Chunks:** {mat['chunk_count']}")
                            st.write(f"**Indexed:** {'✅' if mat['is_indexed'] else '❌'}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

# =============================================================================
# TAB 2: Upload Student Submission
# =============================================================================
with tab2:
    st.header("✍️ Upload Student Submission")
    st.markdown("Upload student homework submission")
    
    if not student_id:
        st.warning("Please ensure database has students. Run seed script.")
        st.stop()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Assignment selection (dynamic)
        if assignments_list:
            assignment_options = {a["display"]: a["id"] for a in assignments_list}
            selected_assignment = st.selectbox(
                "Select Assignment",
                options=list(assignment_options.keys())
            )
            assignment_id = assignment_options[selected_assignment]
        else:
            st.error("No assignments available")
            st.stop()
        
        submission_text = st.text_area(
            "Submission Text (optional)",
            value="",
            help="Additional text or comments"
        )
        
        uploaded_submission = st.file_uploader(
            "Choose PDF file",
            type=['pdf'],
            key="submission_upload"
        )
        
        if st.button("Submit Homework", type="primary", use_container_width=True):
            if not uploaded_submission:
                st.error("Please select a PDF file")
            else:
                with st.spinner("Uploading submission..."):
                    try:
                        # Prepare form data
                        files = {"file": (uploaded_submission.name, uploaded_submission.getvalue(), "application/pdf")}
                        data = {
                            "assignment_id": assignment_id,
                            "student_id": student_id,
                            "submission_text": submission_text
                        }
                        
                        # Upload
                        response = requests.post(
                            f"{API_BASE_URL}/submissions/upload",
                            files=files,
                            data=data,
                            timeout=60
                        )
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.success("✅ Submission uploaded successfully!")
                            
                            with st.expander("📄 Submission Details", expanded=True):
                                st.json(result['submission'])
                        else:
                            st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
                    
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    with col2:
        st.info(f"**Student:** {selected_student}\n\n**Student ID:** {student_id}")
        
        if assignments_list and st.button("📋 View My Submissions"):
            try:
                # For demo, show all submissions for the assignment
                response = requests.get(f"{API_BASE_URL}/submissions/assignment/{assignment_id}")
                if response.status_code == 200:
                    data = response.json()
                    st.success(f"Found {data['total_submissions']} submissions")
                    
                    for sub in data['submissions']:
                        if sub['student_id'] == student_id:
                            with st.expander(f"📄 Attempt #{sub['attempt_number']}"):
                                st.write(f"**File:** {sub['file_name']}")
                                st.write(f"**Status:** {sub['status']}")
                                st.write(f"**Date:** {sub['submission_date']}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

# =============================================================================
# TAB 3: View Statistics
# =============================================================================
with tab3:
    st.header("📊 Vector Store Statistics")
    st.markdown("View statistics about the vector store for the selected section")
    
    if not section_id:
        st.warning("Please select a section")
        st.stop()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Section Information")
        st.write(f"**Section:** {selected_section}")
        st.write(f"**Section ID:** {section_id}")
        
        if st.button("🔍 Get Vector Store Stats"):
            try:
                response = requests.get(f"{API_BASE_URL}/materials/vector-store/stats/{section_id}")
                if response.status_code == 200:
                    data = response.json()
                    
                    st.success("Stats Retrieved!")
                    
                    if data.get('vector_store_collection'):
                        st.metric("Documents in Vector Store", data.get('document_count', 0))
                        st.info(f"Collection: `{data.get('vector_store_collection')}`")
                    else:
                        st.warning("No vector store created yet. Upload materials first!")
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with col2:
        st.subheader("Material Summary")
        
        try:
            response = requests.get(f"{API_BASE_URL}/materials/section/{section_id}")
            if response.status_code == 200:
                data = response.json()
                
                st.metric("Total Materials", data['total_materials'])
                
                if data['materials']:
                    total_chunks = sum(m['chunk_count'] for m in data['materials'])
                    total_size = sum(m['file_size'] for m in data['materials'])
                    
                    st.metric("Total Chunks", total_chunks)
                    st.metric("Total Size", f"{total_size / 1024 / 1024:.2f} MB")
        except:
            pass

# Footer
st.markdown("---")
st.caption("🎓 AI Homework Grading System - Document Upload Test Interface")
st.caption(f"Connected to: {API_BASE_URL}")
