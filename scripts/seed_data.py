#!/usr/bin/env python3
"""
Seed database with sample data for testing.
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add backend directory to path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from app.db.session import SessionLocal
from app.core.logging import setup_logging, logger

# Import all models from package to ensure proper registration
from app.models import (
    Faculty,
    Course,
    Student,
    Enrollment,
    Assignment,
    Material,
    Submission,
    Grade,
    Feedback
)


def seed_database():
    """Seed database with sample data."""
    db = SessionLocal()
    
    try:
        logger.info("=" * 80)
        logger.info("DATABASE SEEDING")
        logger.info("=" * 80)
        
        # Create sample faculty
        logger.info("Creating sample faculty...")
        faculty1 = Faculty(
            first_name="Jane",
            last_name="Smith",
            email="jsmith@sfsu.edu",
            sfsu_id="FAC001",
            department="Computer Science",
            is_active=True
        )
        db.add(faculty1)
        db.flush()
        logger.info(f"  ✓ Created faculty: {faculty1.full_name}")
        
        # Create sample courses
        logger.info("Creating sample courses...")
        course1 = Course(
            course_code="CSC 895",
            course_name="Advanced Topics in Artificial Intelligence",
            description="Graduate-level course covering advanced AI topics including machine learning, NLP, and computer vision.",
            semester="Spring",
            year=2026,
            faculty_id=faculty1.id,
            is_active=True
        )
        
        course2 = Course(
            course_code="CSC 667",
            course_name="Software Engineering",
            description="Principles and practices of software engineering including design patterns, testing, and project management.",
            semester="Spring",
            year=2026,
            faculty_id=faculty1.id,
            is_active=True
        )
        
        db.add_all([course1, course2])
        db.flush()
        logger.info(f"  ✓ Created course: {course1.course_code} - {course1.course_name}")
        logger.info(f"  ✓ Created course: {course2.course_code} - {course2.course_name}")
        
        # Create sample students
        logger.info("Creating sample students...")
        students = [
            Student(
                first_name="John",
                last_name="Doe",
                email="jdoe@mail.sfsu.edu",
                sfsu_id="STU001",
                is_active=True
            ),
            Student(
                first_name="Alice",
                last_name="Johnson",
                email="ajohnson@mail.sfsu.edu",
                sfsu_id="STU002",
                is_active=True
            ),
            Student(
                first_name="Bob",
                last_name="Williams",
                email="bwilliams@mail.sfsu.edu",
                sfsu_id="STU003",
                is_active=True
            )
        ]
        
        db.add_all(students)
        db.flush()
        
        for student in students:
            logger.info(f"  ✓ Created student: {student.full_name}")
        
        # Enroll students in courses
        logger.info("Enrolling students in courses...")
        for student in students:
            enrollment1 = Enrollment(student_id=student.id, course_id=course1.id)
            enrollment2 = Enrollment(student_id=student.id, course_id=course2.id)
            db.add_all([enrollment1, enrollment2])
        
        db.flush()
        logger.info(f"  ✓ Enrolled {len(students)} students in {2} courses")
        
        # Create sample assignments
        logger.info("Creating sample assignments...")
        assignment1 = Assignment(
            title="Homework 1: Machine Learning Fundamentals",
            description="Implement basic ML algorithms including linear regression and classification.",
            course_id=course1.id,
            grading_instructions="""
Grade based on the following criteria:
1. Correctness of implementation (40 points)
2. Code quality and documentation (20 points)
3. Analysis and insights (20 points)
4. Proper use of libraries (10 points)
5. Testing and validation (10 points)

Provide specific feedback on each criterion and suggest improvements where needed.
            """.strip(),
            max_score=100.0,
            due_date=datetime.utcnow() + timedelta(days=14),
            late_submission_allowed=True,
            late_penalty_percent=10.0,
            is_published=True,
            is_active=True
        )
        
        assignment2 = Assignment(
            title="Homework 2: Natural Language Processing",
            description="Build a sentiment analysis system using modern NLP techniques.",
            course_id=course1.id,
            grading_instructions="""
Evaluate the submission based on:
- Model architecture and design choices (30%)
- Performance metrics and evaluation (25%)
- Data preprocessing and feature engineering (20%)
- Documentation and explanation (15%)
- Code organization and best practices (10%)

Be thorough and provide constructive feedback for improvement.
            """.strip(),
            max_score=100.0,
            due_date=datetime.utcnow() + timedelta(days=21),
            late_submission_allowed=True,
            late_penalty_percent=5.0,
            is_published=True,
            is_active=True
        )
        
        db.add_all([assignment1, assignment2])
        db.flush()
        logger.info(f"  ✓ Created assignment: {assignment1.title}")
        logger.info(f"  ✓ Created assignment: {assignment2.title}")
        
        # Commit all changes
        db.commit()
        
        logger.info("")
        logger.info("=" * 80)
        logger.info("DATABASE SEEDING COMPLETE")
        logger.info("=" * 80)
        logger.info("")
        logger.info("Summary:")
        logger.info(f"  • Faculty created: 1")
        logger.info(f"  • Courses created: 2")
        logger.info(f"  • Students created: {len(students)}")
        logger.info(f"  • Enrollments created: {len(students) * 2}")
        logger.info(f"  • Assignments created: 2")
        logger.info("")
        
    except Exception as e:
        logger.error(f"Error seeding database: {e}", exc_info=True)
        db.rollback()
        sys.exit(1)
    
    finally:
        db.close()


if __name__ == "__main__":
    setup_logging()
    seed_database()
