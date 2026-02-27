#!/usr/bin/env python3
"""
Seed database with realistic CS Department data.

This creates:
- Multiple faculty members
- CS courses from SF State catalog
- Multiple sections per course
- Students enrolled in various sections
- Section-specific rubrics
- Assignments with rubrics
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta, time

# Add backend directory to path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from app.db.session import SessionLocal
from app.core.logging import setup_logging, logger

# Import all models
from app.models import (
    Faculty,
    Course,
    Section,
    Student,
    Enrollment,
    Rubric,
    Assignment,
    Material
)


def seed_realistic_data():
    """Seed database with realistic CS Department data."""
    db = SessionLocal()
    
    try:
        logger.info("=" * 80)
        logger.info("DATABASE SEEDING - SF STATE CS DEPARTMENT")
        logger.info("=" * 80)
        
        # =====================================================================
        # CREATE FACULTY (SF State CS Department - https://cs.sfsu.edu/people)
        # =====================================================================
        logger.info("\n[1/7] Creating faculty members...")
        
        # Real SF State CS faculty: Leadership, Faculty, Adjunct, Lecturers.
        # First four are used for section assignments below (CSC 895, 667, 600, 810).
        faculty_members = [
            # Leadership & Faculty (first four used for seeded sections)
            Faculty(first_name="Timothy", last_name="Sun", email="timothysun@sfsu.edu", sfsu_id="FAC001", department="Computer Science", is_active=True),
            Faculty(first_name="Qun", last_name="Wang", email="qunwang@sfsu.edu", sfsu_id="FAC002", department="Computer Science", is_active=True),
            Faculty(first_name="Hui", last_name="Yang", email="huiyang@sfsu.edu", sfsu_id="FAC003", department="Computer Science", is_active=True),
            Faculty(first_name="Kaz", last_name="Okada", email="kazokada@sfsu.edu", sfsu_id="FAC004", department="Computer Science", is_active=True),
            # Department leadership
            Faculty(first_name="Arno", last_name="Puder", email="arno@sfsu.edu", sfsu_id="FAC005", department="Computer Science", is_active=True),
            Faculty(first_name="Anagha", last_name="Kulkarni", email="ak@sfsu.edu", sfsu_id="FAC006", department="Computer Science", is_active=True),
            # Faculty
            Faculty(first_name="Akila", last_name="de Silva", email="desilva@sfsu.edu", sfsu_id="FAC007", department="Computer Science", is_active=True),
            Faculty(first_name="Jingyi", last_name="Wang", email="jingyiwang@sfsu.edu", sfsu_id="FAC008", department="Computer Science", is_active=True),
            Faculty(first_name="Jozo", last_name="Dujmovic", email="jozo@sfsu.edu", sfsu_id="FAC009", department="Computer Science", is_active=True),
            Faculty(first_name="Sanika", last_name="Doolani", email="sanikadoolani@sfsu.edu", sfsu_id="FAC010", department="Computer Science", is_active=True),
            Faculty(first_name="Sara", last_name="El Alaoui", email="selalaoui@sfsu.edu", sfsu_id="FAC011", department="Computer Science", is_active=True),
            Faculty(first_name="Shah Rukh", last_name="Humayoun", email="humayoun@sfsu.edu", sfsu_id="FAC012", department="Computer Science", is_active=True),
            Faculty(first_name="Tracy", last_name="Chen", email="tracychen@sfsu.edu", sfsu_id="FAC013", department="Computer Science", is_active=True),
            Faculty(first_name="Wes", last_name="Bethel", email="ewbethel@sfsu.edu", sfsu_id="FAC014", department="Computer Science", is_active=True),
            Faculty(first_name="Zainab", last_name="Agha", email="zainabagha@sfsu.edu", sfsu_id="FAC015", department="Computer Science", is_active=True),
            # Faculty on leave
            Faculty(first_name="Isabel", last_name="Song", email="hjsong@sfsu.edu", sfsu_id="FAC016", department="Computer Science", is_active=False),
            # Adjunct / Lecturers
            Faculty(first_name="Julia", last_name="Cluceru", email="cluceru@sfsu.edu", sfsu_id="FAC017", department="Computer Science", is_active=True),
            Faculty(first_name="Robert", last_name="Mateescu", email="mateescu@sfsu.edu", sfsu_id="FAC018", department="Computer Science", is_active=True),
            Faculty(first_name="Abdur", last_name="Sikder", email="abdur@sfsu.edu", sfsu_id="FAC019", department="Computer Science", is_active=True),
            Faculty(first_name="Andrew", last_name="Scott", email="ats@sfsu.edu", sfsu_id="FAC020", department="Computer Science", is_active=True),
            Faculty(first_name="Anthony", last_name="Souza", email="ajsouza@sfsu.edu", sfsu_id="FAC021", department="Computer Science", is_active=True),
            Faculty(first_name="Brian", last_name="Parra", email="brianparra@sfsu.edu", sfsu_id="FAC022", department="Computer Science", is_active=True),
            Faculty(first_name="Daniel", last_name="Tomasevich", email="dtomas@sfsu.edu", sfsu_id="FAC023", department="Computer Science", is_active=True),
            Faculty(first_name="Dragutin", last_name="Petkovic", email="petkovic@sfsu.edu", sfsu_id="FAC024", department="Computer Science", is_active=True),
            Faculty(first_name="Duc", last_name="Ta", email="dta@sfsu.edu", sfsu_id="FAC025", department="Computer Science", is_active=True),
            Faculty(first_name="Henry", last_name="Villar", email="jvillar@mail.sfsu.edu", sfsu_id="FAC026", department="Computer Science", is_active=True),
            Faculty(first_name="Hugh", last_name="Hui", email="hhui@sfsu.edu", sfsu_id="FAC027", department="Computer Science", is_active=True),
            Faculty(first_name="Ivan", last_name="Corneillet", email="ivan@sfsu.edu", sfsu_id="FAC028", department="Computer Science", is_active=True),
            Faculty(first_name="Jennifer", last_name="Nelson", email="kerekesj@sfsu.edu", sfsu_id="FAC029", department="Computer Science", is_active=True),
            Faculty(first_name="John", last_name="Roberts", email="jrob@sfsu.edu", sfsu_id="FAC030", department="Computer Science", is_active=True),
            Faculty(first_name="Jose", last_name="Ortiz-Costa", email="jortizco@sfsu.edu", sfsu_id="FAC031", department="Computer Science", is_active=True),
            Faculty(first_name="Joseph", last_name="Hui", email="jhui@sfsu.edu", sfsu_id="FAC032", department="Computer Science", is_active=True),
            Faculty(first_name="Karun", last_name="Mehta", email="kmehta@sfsu.edu", sfsu_id="FAC033", department="Computer Science", is_active=True),
            Faculty(first_name="Kimbrough", last_name="Moore", email="amoore8@sfsu.edu", sfsu_id="FAC034", department="Computer Science", is_active=True),
            Faculty(first_name="Mark", last_name="Davis", email="markkdavis@sfsu.edu", sfsu_id="FAC035", department="Computer Science", is_active=True),
            Faculty(first_name="Matt", last_name="Pico", email="mpico@sfsu.edu", sfsu_id="FAC036", department="Computer Science", is_active=True),
            Faculty(first_name="Michael", last_name="Savvides", email="msavvides@sfsu.edu", sfsu_id="FAC037", department="Computer Science", is_active=True),
            Faculty(first_name="Nina", last_name="Mir", email="nina@sfsu.edu", sfsu_id="FAC038", department="Computer Science", is_active=True),
            Faculty(first_name="Robert", last_name="Bierman", email="bierman@sfsu.edu", sfsu_id="FAC039", department="Computer Science", is_active=True),
            Faculty(first_name="William", last_name="Hsu", email="whsu@sfsu.edu", sfsu_id="FAC040", department="Computer Science", is_active=True),
        ]
        
        db.add_all(faculty_members)
        db.flush()
        
        for faculty in faculty_members:
            logger.info(f"  ✓ {faculty.full_name} ({faculty.email})")
        
        # =====================================================================
        # CREATE COURSES (SF State CS Courses)
        # =====================================================================
        logger.info("\n[2/7] Creating CS courses...")
        
        courses = [
            Course(
                course_code="CSC 895",
                course_name="Advanced Topics in Artificial Intelligence",
                description="Graduate-level course covering advanced AI topics including machine learning, NLP, and computer vision.",
                department="Computer Science",
                prerequisites="CSC 600 or equivalent",
                is_active=True
            ),
            Course(
                course_code="CSC 667",
                course_name="Software Engineering",
                description="Principles and practices of software engineering including design patterns, testing, and project management.",
                department="Computer Science",
                prerequisites="CSC 340",
                is_active=True
            ),
            Course(
                course_code="CSC 600",
                course_name="Introduction to Machine Learning",
                description="Fundamental concepts and techniques in machine learning, including supervised and unsupervised learning.",
                department="Computer Science",
                prerequisites="CSC 413, MATH 227",
                is_active=True
            ),
            Course(
                course_code="CSC 810",
                course_name="Analysis of Algorithms II",
                description="Advanced algorithms and their analysis, including dynamic programming, greedy algorithms, and graph algorithms.",
                department="Computer Science",
                prerequisites="CSC 410",
                is_active=True
            ),
        ]
        
        db.add_all(courses)
        db.flush()
        
        for course in courses:
            logger.info(f"  ✓ {course.course_code}: {course.course_name}")
        
        # =====================================================================
        # CREATE SECTIONS (Multiple sections per course)
        # =====================================================================
        logger.info("\n[3/7] Creating course sections...")
        
        sections = [
            # CSC 895 - Two sections, different professors
            Section(
                course_id=courses[0].id,
                faculty_id=faculty_members[0].id,
                section_number="01",
                semester="Spring",
                year=2026,
                days_of_week="MW",
                start_time=time(14, 0),  # 2:00 PM
                end_time=time(15, 30),   # 3:30 PM
                location="Thornton Hall 101",
                max_students=30,
                vector_store_collection_id=f"csc895_01_spring2026",
                is_active=True
            ),
            Section(
                course_id=courses[0].id,
                faculty_id=faculty_members[1].id,
                section_number="02",
                semester="Spring",
                year=2026,
                days_of_week="TTh",
                start_time=time(16, 0),  # 4:00 PM
                end_time=time(17, 30),   # 5:30 PM
                location="Thornton Hall 203",
                max_students=25,
                vector_store_collection_id=f"csc895_02_spring2026",
                is_active=True
            ),
            
            # CSC 667 - Three sections
            Section(
                course_id=courses[1].id,
                faculty_id=faculty_members[1].id,
                section_number="01",
                semester="Spring",
                year=2026,
                days_of_week="MW",
                start_time=time(10, 0),  # 10:00 AM
                end_time=time(11, 30),   # 11:30 AM
                location="Thornton Hall 102",
                max_students=35,
                vector_store_collection_id=f"csc667_01_spring2026",
                is_active=True
            ),
            Section(
                course_id=courses[1].id,
                faculty_id=faculty_members[2].id,
                section_number="02",
                semester="Spring",
                year=2026,
                days_of_week="TTh",
                start_time=time(13, 0),  # 1:00 PM
                end_time=time(14, 30),   # 2:30 PM
                location="Thornton Hall 105",
                max_students=35,
                vector_store_collection_id=f"csc667_02_spring2026",
                is_active=True
            ),
            Section(
                course_id=courses[1].id,
                faculty_id=faculty_members[2].id,
                section_number="03",
                semester="Spring",
                year=2026,
                days_of_week="MW",
                start_time=time(17, 0),  # 5:00 PM
                end_time=time(18, 30),   # 6:30 PM
                location="Online",
                max_students=40,
                vector_store_collection_id=f"csc667_03_spring2026",
                is_active=True
            ),
            
            # CSC 600 - Two sections
            Section(
                course_id=courses[2].id,
                faculty_id=faculty_members[0].id,
                section_number="01",
                semester="Spring",
                year=2026,
                days_of_week="MWF",
                start_time=time(9, 0),   # 9:00 AM
                end_time=time(10, 0),    # 10:00 AM
                location="Thornton Hall 201",
                max_students=40,
                vector_store_collection_id=f"csc600_01_spring2026",
                is_active=True
            ),
            Section(
                course_id=courses[2].id,
                faculty_id=faculty_members[0].id,
                section_number="02",
                semester="Spring",
                year=2026,
                days_of_week="TTh",
                start_time=time(11, 0),  # 11:00 AM
                end_time=time(12, 30),   # 12:30 PM
                location="Thornton Hall 201",
                max_students=40,
                vector_store_collection_id=f"csc600_02_spring2026",
                is_active=True
            ),
            Section(
                course_id=courses[3].id,
                faculty_id=faculty_members[3].id,
                section_number="01",
                semester="Spring",
                year=2026,
                days_of_week="TTh",
                start_time=time(17, 0),  # 5:00 PM
                end_time=time(18, 30),   # 6:30 PM
                location="Thornton Hall 804",
                max_students=20,
                vector_store_collection_id=f"csc810_01_spring2026",
                is_active=True
            ),
        ]
        
        db.add_all(sections)
        db.flush()
        
        for section in sections:
            course = next(c for c in courses if c.id == section.course_id)
            faculty = next(f for f in faculty_members if f.id == section.faculty_id)
            logger.info(f"  ✓ {course.course_code}-{section.section_number} ({faculty.last_name}, {section.schedule_display})")
        
        # =====================================================================
        # CREATE STUDENTS
        # =====================================================================
        logger.info("\n[4/7] Creating students...")
        
        students = [
            Student(first_name="Alice", last_name="Anderson", email="aalice@mail.sfsu.edu", sfsu_id="STU001", is_active=True),
            Student(first_name="Bob", last_name="Brown", email="bbrown@mail.sfsu.edu", sfsu_id="STU002", is_active=True),
            Student(first_name="Carol", last_name="Chen", email="cchen@mail.sfsu.edu", sfsu_id="STU003", is_active=True),
            Student(first_name="David", last_name="Davis", email="ddavis@mail.sfsu.edu", sfsu_id="STU004", is_active=True),
            Student(first_name="Emma", last_name="Evans", email="eevans@mail.sfsu.edu", sfsu_id="STU005", is_active=True),
            Student(first_name="Frank", last_name="Foster", email="ffoster@mail.sfsu.edu", sfsu_id="STU006", is_active=True),
            Student(first_name="Grace", last_name="Garcia", email="ggarcia@mail.sfsu.edu", sfsu_id="STU007", is_active=True),
            Student(first_name="Henry", last_name="Harris", email="hharris@mail.sfsu.edu", sfsu_id="STU008", is_active=True),
        ]
        
        db.add_all(students)
        db.flush()
        
        logger.info(f"  ✓ Created {len(students)} students")
        
        # =====================================================================
        # CREATE ENROLLMENTS
        # =====================================================================
        logger.info("\n[5/7] Creating enrollments...")
        
        enrollments = []
        enrollment_count = 0
        
        # Enroll students in various sections
        # CSC 895-01: 5 students
        for student in students[:5]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[0].id, status="active"))
            enrollment_count += 1
        
        # CSC 895-02: 4 students
        for student in students[3:7]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[1].id, status="active"))
            enrollment_count += 1
        
        # CSC 667-01: 6 students
        for student in students[:6]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[2].id, status="active"))
            enrollment_count += 1
        
        # CSC 667-02: 5 students
        for student in students[2:7]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[3].id, status="active"))
            enrollment_count += 1
        
        # CSC 600-01: 7 students
        for student in students[:7]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[5].id, status="active"))
            enrollment_count += 1

        # CSC 810-01 (8th section): 6 students — Alice, Bob, Carol, David, Emma, Frank
        for student in students[:6]:
            enrollments.append(Enrollment(student_id=student.id, section_id=sections[6].id, status="active"))
            enrollment_count += 1
        
        db.add_all(enrollments)
        db.flush()
        
        logger.info(f"  ✓ Created {enrollment_count} enrollments across {len(sections)} sections")
        
        # =====================================================================
        # CREATE RUBRICS
        # =====================================================================
        logger.info("\n[6/7] Creating section-specific rubrics...")
        
        # Rubric for CSC 895-01 (Programming Assignments)
        rubric_895_01 = Rubric(
            section_id=sections[0].id,
            rubric_name="AI Programming Assignment Rubric",
            description="Standard rubric for AI programming assignments",
            criteria={
                "categories": [
                    {
                        "name": "Correctness",
                        "weight": 40,
                        "description": "Does the code produce correct results?",
                        "criteria": ["All test cases pass", "Edge cases handled", "Proper error handling"]
                    },
                    {
                        "name": "Code Quality",
                        "weight": 30,
                        "description": "Is the code well-written and maintainable?",
                        "criteria": ["Clear variable names", "Proper documentation", "DRY principle followed"]
                    },
                    {
                        "name": "Algorithm Efficiency",
                        "weight": 20,
                        "description": "Is the algorithm efficient?",
                        "criteria": ["Time complexity considered", "Space complexity optimized"]
                    },
                    {
                        "name": "Documentation",
                        "weight": 10,
                        "description": "Is the submission well-documented?",
                        "criteria": ["README provided", "Comments explain logic", "Usage examples included"]
                    }
                ]
            },
            grading_instructions="""
            Evaluate the AI implementation thoroughly. Focus on:
            1. Correctness: Does it work as expected?
            2. Code quality: Is it readable and maintainable?
            3. Efficiency: Could it be optimized?
            4. Documentation: Can someone understand and use it?
            
            Be fair but thorough. Provide specific examples of what worked well
            and what needs improvement.
            """,
            max_score=100.0,
            is_active=True,
            is_default=True
        )
        
        # Rubric for CSC 667 sections (Software Engineering)
        rubric_667 = Rubric(
            section_id=sections[2].id,
            rubric_name="Software Engineering Assignment Rubric",
            description="Rubric for software engineering projects",
            criteria={
                "categories": [
                    {
                        "name": "Requirements Implementation",
                        "weight": 35,
                        "description": "Are all requirements met?",
                        "criteria": ["All features implemented", "Meets specifications", "User stories completed"]
                    },
                    {
                        "name": "Design & Architecture",
                        "weight": 25,
                        "description": "Is the design sound?",
                        "criteria": ["Design patterns used appropriately", "Modular architecture", "Separation of concerns"]
                    },
                    {
                        "name": "Testing",
                        "weight": 20,
                        "description": "Is the code properly tested?",
                        "criteria": ["Unit tests provided", "Good test coverage", "Integration tests included"]
                    },
                    {
                        "name": "Code Quality",
                        "weight": 20,
                        "description": "Is the code professional quality?",
                        "criteria": ["Follows style guide", "Well-documented", "No code smells"]
                    }
                ]
            },
            grading_instructions="""
            Evaluate this as a professional software engineering project.
            Consider industry best practices and standards.
            Look for evidence of good software engineering principles.
            """,
            max_score=100.0,
            is_active=True,
            is_default=True
        )

        rubric_810 = Rubric(
            section_id=sections[6].id,
            rubric_name="Analysis of Algorithms II Assignment Rubric",
            description="Rubric for analysis of algorithms II assignments",
            criteria={
                "categories": [
                    {
                        "name": "Correctness",
                        "weight": 40,
                        "description": "Does the solution produce correct results?",
                        "criteria": ["All test cases pass", "Edge cases handled", "Proper error handling"]
                    },
                    {
                        "name": "Algorithm Efficiency",
                        "weight": 30,
                        "description": "Is the algorithm efficient?",
                        "criteria": ["Time complexity considered", "Space complexity optimized"]
                    },
                    {
                        "name": "Documentation",
                        "weight": 20,
                        "description": "Is the submission well-documented?",
                        "criteria": ["README provided", "Comments explain logic", "Usage examples included"]
                    }
                ]
            },
            grading_instructions="""
            Evaluate the analysis of algorithms II solution thoroughly. Focus on:
            1. Correctness: Does it work as expected?
            2. Algorithm efficiency: Is it efficient?
            3. Documentation: Can someone understand and use it?

            Be fair but thorough. Provide specific examples of what worked well
            and what needs improvement.
            """,
            max_score=100.0,
            is_active=True,
            is_default=True
        )
        
        db.add_all([rubric_895_01, rubric_667])
        db.flush()
        
        logger.info(f"  ✓ Created {2} section-specific rubrics")
        
        # =====================================================================
        # CREATE ASSIGNMENTS
        # =====================================================================
        logger.info("\n[7/7] Creating assignments...")
        
        assignments = [
            # CSC 895-01 assignments
            Assignment(
                section_id=sections[0].id,
                rubric_id=rubric_895_01.id,
                title="Homework 1: Neural Network Implementation",
                description="Implement a neural network from scratch using NumPy.",
                max_score=100.0,
                due_date=datetime.utcnow() + timedelta(days=14),
                late_submission_allowed=True,
                late_penalty_percent=10.0,
                is_published=True,
                is_active=True
            ),
            Assignment(
                section_id=sections[0].id,
                rubric_id=rubric_895_01.id,
                title="Homework 2: Natural Language Processing",
                description="Build a sentiment analysis system using transformers.",
                max_score=100.0,
                due_date=datetime.utcnow() + timedelta(days=21),
                late_submission_allowed=True,
                late_penalty_percent=5.0,
                is_published=True,
                is_active=True
            ),
            
            # CSC 667-01 assignments
            Assignment(
                section_id=sections[2].id,
                rubric_id=rubric_667.id,
                title="Project 1: Design Patterns Implementation",
                description="Implement a software system using at least 3 design patterns.",
                max_score=100.0,
                due_date=datetime.utcnow() + timedelta(days=28),
                late_submission_allowed=False,
                is_published=True,
                is_active=True
            ),

            Assignment(
                section_id=sections[6].id,
                rubric_id=rubric_810.id,
                title="Homework 1: Analysis of Algorithms II",
                description="Analyze the efficiency of the given algorithm.",
                max_score=100.0,
                due_date=datetime.utcnow() + timedelta(days=14),
                late_submission_allowed=True,
                late_penalty_percent=10.0,
                is_published=True,
                is_active=True
            ),
        ]
        
        db.add_all(assignments)
        db.flush()
        
        logger.info(f"  ✓ Created {len(assignments)} assignments")
        
        # =====================================================================
        # COMMIT ALL CHANGES
        # =====================================================================
        db.commit()
        
        logger.info("\n" + "=" * 80)
        logger.info("DATABASE SEEDING COMPLETE")
        logger.info("=" * 80)
        logger.info("\nSummary:")
        logger.info(f"  • Faculty: {len(faculty_members)}")
        logger.info(f"  • Courses: {len(courses)}")
        logger.info(f"  • Sections: {len(sections)}")
        logger.info(f"  • Students: {len(students)}")
        logger.info(f"  • Enrollments: {enrollment_count}")
        logger.info(f"  • Rubrics: 2")
        logger.info(f"  • Assignments: {len(assignments)}")
        logger.info("\nKey Features:")
        logger.info("  ✓ Multiple sections per course")
        logger.info("  ✓ Same professor teaching multiple sections")
        logger.info("  ✓ Different professors for same course")
        logger.info("  ✓ Section-specific vector store collections")
        logger.info("  ✓ Custom rubrics per section")
        logger.info("  ✓ Students enrolled in multiple sections")
        logger.info("")
        
    except Exception as e:
        logger.error(f"Error seeding database: {e}", exc_info=True)
        db.rollback()
        sys.exit(1)
    
    finally:
        db.close()


if __name__ == "__main__":
    setup_logging()
    seed_realistic_data()
