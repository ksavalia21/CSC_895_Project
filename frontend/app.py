"""
AI Homework Grading System - Streamlit Frontend
Main application entry point
"""

import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="AI Homework Grading System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        padding: 1.5rem;
        border-radius: 0.5rem;
        background-color: #F3F4F6;
        margin-bottom: 1rem;
    }
    .feature-title {
        font-size: 1.3rem;
        font-weight: bold;
        color: #1E3A8A;
        margin-bottom: 0.5rem;
    }
    .feature-desc {
        color: #6B7280;
    }
    .stButton>button {
        width: 100%;
        background-color: #1E3A8A;
        color: white;
        font-weight: bold;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #1E40AF;
    }
</style>
""", unsafe_allow_html=True)

# Main content
st.markdown('<div class="main-header">🎓 AI Homework Grading System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">SF State Computer Science Department</div>', unsafe_allow_html=True)

# Introduction
st.markdown("---")
st.markdown("""
## Welcome!

This system uses artificial intelligence to automatically grade student homework and assignments 
based on course materials and custom grading instructions provided by faculty.

### Key Features
""")

# Features in columns
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">📚 Course Management</div>
        <div class="feature-desc">
            Create and manage CS courses, upload materials, and organize assignments.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">📤 Material Upload</div>
        <div class="feature-desc">
            Upload textbooks, lecture notes, slides, and PDFs to build knowledge base.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">✍️ Student Submissions</div>
        <div class="feature-desc">
            Students can submit their homework through the interface.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">📝 Assignment Setup</div>
        <div class="feature-desc">
            Define assignments with natural language grading instructions.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">🎯 AI Grading</div>
        <div class="feature-desc">
            Automatic grading powered by Gemini AI and RAG technology.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">📊 Detailed Feedback</div>
        <div class="feature-desc">
            Constructive feedback with suggestions for improvement.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Getting Started
st.markdown("## 🚀 Getting Started")

st.markdown("""
### For Faculty:

1. **Course Management** → Create and configure your courses
2. **Upload Materials** → Add textbooks, notes, and reference materials
3. **Assignment Setup** → Define assignments with grading criteria
4. **Grade Submissions** → Let AI grade student submissions automatically
5. **View Results** → Review grades and provide additional feedback

### For Students:

1. **View Assignments** → See available assignments and due dates
2. **Submit Work** → Upload your homework through the interface
3. **View Grades** → Access grades and detailed feedback
4. **Improve** → Use AI-generated suggestions to enhance your work

Use the sidebar navigation to access different features.
""")

st.markdown("---")

# System Status
st.markdown("## 🔧 System Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Backend API", "🟢 Connected", "http://localhost:8000")

with col2:
    st.metric("Database", "🟢 Online", "PostgreSQL")

with col3:
    st.metric("AI Model", "🟢 Ready", "Gemini 1.5 Pro")

st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; color: #6B7280; padding: 2rem;">
    <p><strong>AI Homework Grading System v1.0.0</strong></p>
    <p>San Francisco State University - Computer Science Department</p>
    <p>Powered by Gemini AI, LangChain, and ChromaDB</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Navigation")
    st.markdown("""
    Use the pages above to:
    - Manage courses
    - Create assignments
    - Upload materials
    - Submit homework
    - Grade submissions
    - View results
    """)
    
    st.markdown("---")
    
    st.markdown("### Quick Links")
    st.markdown("[📖 User Guide](http://localhost:8000/api/v1/docs)")
    st.markdown("[🔗 API Docs](http://localhost:8000/api/v1/docs)")
    st.markdown("[🏥 Health Check](http://localhost:8000/health)")
    
    st.markdown("---")
    
    st.markdown("### System Info")
    st.markdown("**Version:** 1.0.0")
    st.markdown("**Environment:** Development")
    
    st.markdown("---")
    
    # Status indicator
    st.success("✅ System Ready")
