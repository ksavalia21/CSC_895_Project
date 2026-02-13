"""
Simple Streamlit UI for Testing Document Upload & Processing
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

# Sidebar for section selection
with st.sidebar:
    st.header("Configuration")
    
    # Hard-coded test data (from seed)
    st.subheader("Test Sections")
    sections = {
        "CSC 895-01 (Smith)": 1,
        "CSC 895-02 (Chen)": 2,
        "CSC 667-01 (Chen)": 3,
        "CSC 667-02 (Johnson)": 4,
        "CSC 600-01 (Smith)": 6
    }
    
    selected_section = st.selectbox(
        "Select Section",
        options=list(sections.keys())
    )
    section_id = sections[selected_section]
    
    st.info(f"Section ID: {section_id}")
    
    st.markdown("---")
    
    st.subheader("Test Students")
    students = {
        "Alice Anderson": 1,
        "Bob Brown": 2,
        "Carol Chen": 3,
        "David Davis": 4
    }
    
    selected_student = st.selectbox(
        "Select Student",
        options=list(students.keys())
    )
    student_id = students[selected_student]
    
    st.info(f"Student ID: {student_id}")

# Main content
tab1, tab2, tab3 = st.tabs(["📚 Upload Material", "✍️ Upload Submission", "📊 View Stats"])

# =============================================================================
# TAB 1: Upload Course Material (Professor)
# =============================================================================
with tab1:
    st.header("📚 Upload Course Material")
    st.markdown("Upload professor's study materials (PDFs) for RAG knowledge base")
    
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
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Assignment selection (hard-coded from seed data)
        assignments = {
            "HW1: Neural Network (CSC 895-01)": 1,
            "HW2: NLP (CSC 895-01)": 2,
            "Project 1: Design Patterns (CSC 667-01)": 3
        }
        
        selected_assignment = st.selectbox(
            "Select Assignment",
            options=list(assignments.keys())
        )
        assignment_id = assignments[selected_assignment]
        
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
        
        if st.button("📋 View My Submissions"):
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
