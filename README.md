# AI-Powered Homework Grading System
**SF State Computer Science Department**

## Project Overview
An intelligent system powered by AI models to automatically grade student homework and assignments using knowledge extracted from class materials, textbooks, professor's notes, and PDFs. The system provides grades based on custom natural-language instructions and offers constructive feedback.

## Architecture

### Backend (`/backend`)
- **FastAPI** RESTful API server
- **PostgreSQL** for persistent data storage
- **ChromaDB** for vector embeddings
- **LangChain** for RAG orchestration
- **Gemini API** for LLM capabilities

### Frontend (`/frontend`)
- **Streamlit** faculty interface for demo

### Document Processing (`/backend/services/document_processor`)
- PDF extraction and chunking
- Text preprocessing
- Metadata extraction

### Vector Store (`/backend/services/vector_store`)
- Embedding generation
- Similarity search
- RAG retrieval

## Project Structure

```
CSC 895 Project/
│
├── backend/                          # Backend API application
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # FastAPI application entry point
│   │   ├── config.py                 # Configuration & environment variables
│   │   │
│   │   ├── api/                      # API routes/endpoints
│   │   │   ├── __init__.py
│   │   │   ├── v1/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── courses.py        # Course management endpoints
│   │   │   │   ├── assignments.py    # Assignment endpoints
│   │   │   │   ├── submissions.py    # Student submission endpoints
│   │   │   │   ├── grading.py        # Grading endpoints
│   │   │   │   ├── materials.py      # Course material upload endpoints
│   │   │   │   └── feedback.py       # Feedback endpoints
│   │   │
│   │   ├── models/                   # Database models (SQLAlchemy)
│   │   │   ├── __init__.py
│   │   │   ├── base.py               # Base model class
│   │   │   ├── course.py             # Course model
│   │   │   ├── faculty.py            # Faculty model
│   │   │   ├── student.py            # Student model
│   │   │   ├── assignment.py         # Assignment model
│   │   │   ├── submission.py         # Submission model
│   │   │   ├── grade.py              # Grade model
│   │   │   ├── material.py           # Course material model
│   │   │   └── feedback.py           # Feedback model
│   │   │
│   │   ├── schemas/                  # Pydantic schemas (request/response)
│   │   │   ├── __init__.py
│   │   │   ├── course.py
│   │   │   ├── faculty.py
│   │   │   ├── student.py
│   │   │   ├── assignment.py
│   │   │   ├── submission.py
│   │   │   ├── grade.py
│   │   │   ├── material.py
│   │   │   └── feedback.py
│   │   │
│   │   ├── services/                 # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── document_processor/   # Document processing service
│   │   │   │   ├── __init__.py
│   │   │   │   ├── pdf_extractor.py  # PDF text extraction
│   │   │   │   ├── text_chunker.py   # Text chunking strategies
│   │   │   │   └── preprocessor.py   # Text preprocessing
│   │   │   │
│   │   │   ├── vector_store/         # Vector database service
│   │   │   │   ├── __init__.py
│   │   │   │   ├── chroma_client.py  # ChromaDB client wrapper
│   │   │   │   ├── embeddings.py     # Embedding generation
│   │   │   │   └── retrieval.py      # Document retrieval
│   │   │   │
│   │   │   ├── llm/                  # LLM service
│   │   │   │   ├── __init__.py
│   │   │   │   ├── gemini_client.py  # Gemini API client
│   │   │   │   ├── prompt_templates.py # Prompt engineering
│   │   │   │   └── chain_builder.py  # LangChain chains
│   │   │   │
│   │   │   ├── grading/              # Grading service
│   │   │   │   ├── __init__.py
│   │   │   │   ├── grader.py         # Main grading logic
│   │   │   │   ├── rubric_parser.py  # Parse natural language rubrics
│   │   │   │   └── feedback_generator.py # Generate feedback
│   │   │   │
│   │   │   └── rag/                  # RAG orchestration
│   │   │       ├── __init__.py
│   │   │       ├── context_builder.py # Build context from materials
│   │   │       └── query_engine.py   # Query processing
│   │   │
│   │   ├── db/                       # Database configuration
│   │   │   ├── __init__.py
│   │   │   ├── session.py            # Database session management
│   │   │   ├── base.py               # Base database setup
│   │   │   └── migrations/           # Alembic migrations (future)
│   │   │
│   │   ├── core/                     # Core utilities
│   │   │   ├── __init__.py
│   │   │   ├── security.py           # Authentication & authorization
│   │   │   ├── logging.py            # Logging configuration
│   │   │   └── exceptions.py         # Custom exceptions
│   │   │
│   │   └── utils/                    # Utility functions
│   │       ├── __init__.py
│   │       ├── file_handler.py       # File upload/download utilities
│   │       └── validators.py         # Input validators
│   │
│   ├── tests/                        # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py               # Pytest configuration
│   │   ├── unit/                     # Unit tests
│   │   │   ├── test_document_processor.py
│   │   │   ├── test_vector_store.py
│   │   │   ├── test_llm.py
│   │   │   └── test_grading.py
│   │   └── integration/              # Integration tests
│   │       ├── test_api.py
│   │       └── test_grading_flow.py
│   │
│   └── requirements.txt              # Backend Python dependencies
│
├── frontend/                         # Streamlit UI
│   ├── app.py                        # Main Streamlit application
│   ├── pages/                        # Multi-page app structure
│   │   ├── 1_📚_Course_Management.py
│   │   ├── 2_📝_Assignment_Setup.py
│   │   ├── 3_📤_Upload_Materials.py
│   │   ├── 4_✍️_Student_Submission.py
│   │   ├── 5_🎯_Grade_Submissions.py
│   │   └── 6_📊_View_Results.py
│   │
│   ├── components/                   # Reusable UI components
│   │   ├── __init__.py
│   │   ├── sidebar.py
│   │   ├── file_uploader.py
│   │   └── grade_display.py
│   │
│   ├── utils/                        # Frontend utilities
│   │   ├── __init__.py
│   │   ├── api_client.py             # Backend API client
│   │   └── session_state.py          # Session management
│   │
│   └── requirements.txt              # Frontend Python dependencies
│
├── data/                             # Data directory (gitignored)
│   ├── uploads/                      # Uploaded files
│   │   ├── materials/                # Course materials
│   │   └── submissions/              # Student submissions
│   ├── chroma_db/                    # ChromaDB storage
│   └── logs/                         # Application logs
│
├── scripts/                          # Utility scripts
│   ├── init_db.py                    # Initialize database schema
│   ├── seed_data.py                  # Seed sample data for testing
│   ├── backup_db.py                  # Database backup script
│   └── clear_vector_store.py        # Clear ChromaDB
│
├── docs/                             # Documentation
│   ├── architecture.md               # System architecture
│   ├── api_reference.md              # API documentation
│   ├── deployment.md                 # Deployment guide
│   └── user_guide.md                 # End-user guide
│
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore rules
├── requirements.txt                  # Root level dependencies
├── INSTALLATION_GUIDE.md             # Installation instructions
└── README.md                         # Project overview
```

## Technology Stack

### Backend
- **Python 3.11+**: Core programming language
- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for serving FastAPI
- **PostgreSQL**: Relational database for structured data
- **SQLAlchemy**: ORM for database operations
- **Alembic**: Database migration tool (future)

### AI/ML
- **Gemini API**: Large Language Model for grading and feedback
- **LangChain**: Framework for LLM orchestration and RAG
- **ChromaDB**: Vector database for embeddings and similarity search

### Document Processing
- **PyPDF2/pdfplumber**: PDF text extraction
- **python-docx**: Word document processing (future)

### Frontend
- **Streamlit**: Rapid UI development for faculty interface

### Utilities
- **python-dotenv**: Environment variable management
- **Pydantic**: Data validation and settings management
- **pytest**: Testing framework

## Key Features

### For Faculty
1. **Course Management**: Create and manage CS courses
2. **Assignment Setup**: Define assignments with custom grading instructions
3. **Material Upload**: Upload textbooks, notes, slides, PDFs
4. **Automated Grading**: AI-powered grading based on uploaded materials
5. **Custom Rubrics**: Natural language grading instructions
6. **Feedback Generation**: Automatic constructive feedback for students

### For Students (Future)
1. **Assignment Submission**: Upload homework via web interface
2. **View Grades**: See grades and detailed feedback
3. **Improvement Suggestions**: AI-generated suggestions for improvement

## Database Schema (High-Level)

### Core Entities
- **Faculty**: Professors and instructors
- **Course**: CS courses (e.g., CSC 101, CSC 895)
- **Student**: Student information
- **Assignment**: Homework/assignment definitions
- **Material**: Course materials (PDFs, notes, etc.)
- **Submission**: Student homework submissions
- **Grade**: Grading results
- **Feedback**: Detailed feedback for students

## API Endpoints (Planned)

### Courses
- `POST /api/v1/courses/` - Create course
- `GET /api/v1/courses/` - List all courses
- `GET /api/v1/courses/{id}` - Get course details
- `PUT /api/v1/courses/{id}` - Update course
- `DELETE /api/v1/courses/{id}` - Delete course

### Assignments
- `POST /api/v1/assignments/` - Create assignment
- `GET /api/v1/assignments/` - List assignments
- `GET /api/v1/assignments/{id}` - Get assignment details
- `PUT /api/v1/assignments/{id}` - Update assignment

### Materials
- `POST /api/v1/materials/` - Upload course material
- `GET /api/v1/materials/` - List materials
- `DELETE /api/v1/materials/{id}` - Delete material

### Submissions
- `POST /api/v1/submissions/` - Submit homework
- `GET /api/v1/submissions/` - List submissions
- `GET /api/v1/submissions/{id}` - Get submission details

### Grading
- `POST /api/v1/grading/grade` - Grade a submission
- `POST /api/v1/grading/batch` - Grade multiple submissions

## RAG Architecture

1. **Document Ingestion**: Upload course materials (PDFs, notes)
2. **Text Extraction**: Extract text from documents
3. **Chunking**: Split text into semantic chunks
4. **Embedding**: Generate embeddings using Gemini
5. **Vector Storage**: Store in ChromaDB
6. **Retrieval**: Query relevant chunks for grading context
7. **Augmentation**: Build context for LLM prompt
8. **Generation**: Generate grade and feedback using Gemini

## Security Considerations

- API key management via environment variables
- Input validation using Pydantic
- SQL injection prevention via SQLAlchemy ORM
- File upload validation and sanitization
- Rate limiting (future)
- Authentication/Authorization (future)

## Development Workflow

1. **Setup Environment**: Follow INSTALLATION_GUIDE.md
2. **Configure**: Set up .env file with API keys
3. **Initialize DB**: Run `python scripts/init_db.py`
4. **Start Backend**: `cd backend && uvicorn app.main:app --reload`
5. **Start Frontend**: `cd frontend && streamlit run app.py`
6. **Test**: `cd backend && pytest`

## Deployment Considerations (Future)

- **Backend**: Deploy to cloud (AWS, GCP, Azure)
- **Database**: Managed PostgreSQL service
- **Vector Store**: Persistent ChromaDB or managed service
- **Frontend**: Streamlit Cloud or containerized deployment
- **File Storage**: Cloud storage (S3, GCS) for uploads
- **Monitoring**: Application monitoring and logging
- **CI/CD**: Automated testing and deployment pipeline

## Maintenance

- Regular dependency updates
- Database backups
- Vector store backups
- Log rotation
- Performance monitoring
- API versioning for backward compatibility

## Contributing

This is a research project for SF State CS Department. For questions or contributions, please contact the project maintainer.

## License

[To be determined]

---

**Project Status**: Initial Setup Phase  
**Last Updated**: February 12, 2026
