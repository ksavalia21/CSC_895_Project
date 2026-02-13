"""
Course model representing CS courses at SF State.
"""

from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base import Base


class Course(Base):
    """
    Course model for CS Department courses.
    """
    
    __tablename__ = "courses"
    
    # Course Information
    course_code = Column(String(20), unique=True, nullable=False, index=True)  # e.g., "CSC 895"
    course_name = Column(String(255), nullable=False)  # e.g., "Advanced Topics in AI"
    description = Column(Text, nullable=True)
    
    # Semester Information
    semester = Column(String(20), nullable=False)  # e.g., "Spring 2026"
    year = Column(Integer, nullable=False)  # e.g., 2026
    
    # Faculty Assignment
    faculty_id = Column(Integer, ForeignKey("faculty.id"), nullable=False)
    
    # Course Status
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Relationships
    faculty = relationship("Faculty", back_populates="courses")
    assignments = relationship("Assignment", back_populates="course", cascade="all, delete-orphan")
    materials = relationship("Material", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Course(id={self.id}, code={self.course_code}, name={self.course_name})>"
