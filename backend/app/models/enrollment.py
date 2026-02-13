"""
Enrollment model representing student course enrollments.
"""

from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from app.models.base import Base


class Enrollment(Base):
    """
    Enrollment model linking students to courses.
    """
    
    __tablename__ = "enrollments"
    __table_args__ = (
        UniqueConstraint('student_id', 'course_id', name='unique_student_course'),
    )
    
    # Foreign Keys
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Relationships
    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
    
    def __repr__(self):
        return f"<Enrollment(id={self.id}, student_id={self.student_id}, course_id={self.course_id})>"
