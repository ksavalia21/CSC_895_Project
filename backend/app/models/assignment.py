"""
Assignment model representing homework/assignments for courses.
"""

from datetime import datetime
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship

from app.models.base import Base


class Assignment(Base):
    """
    Assignment/Homework model.
    """
    
    __tablename__ = "assignments"
    
    # Assignment Information
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # Course Association
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Grading Instructions (Natural Language)
    grading_instructions = Column(Text, nullable=False)
    max_score = Column(Float, default=100.0, nullable=False)
    
    # Deadlines
    due_date = Column(DateTime, nullable=False)
    late_submission_allowed = Column(Boolean, default=False, nullable=False)
    late_penalty_percent = Column(Float, default=0.0, nullable=False)  # Penalty per day
    
    # Status
    is_published = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Relationships
    course = relationship("Course", back_populates="assignments")
    submissions = relationship("Submission", back_populates="assignment", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Assignment(id={self.id}, title={self.title}, course_id={self.course_id})>"
    
    def is_overdue(self):
        """Check if assignment is past due date."""
        return datetime.utcnow() > self.due_date
