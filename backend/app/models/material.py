"""
Material model representing course materials (PDFs, notes, etc.).
"""

from sqlalchemy import Column, String, Integer, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
import enum

from app.models.base import Base


class MaterialType(str, enum.Enum):
    """Material type enumeration."""
    PDF = "pdf"
    TEXTBOOK = "textbook"
    NOTES = "notes"
    SLIDES = "slides"
    DOCUMENT = "document"
    OTHER = "other"


class Material(Base):
    """
    Course Material model.
    """
    
    __tablename__ = "materials"
    
    # Material Information
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    material_type = Column(Enum(MaterialType), default=MaterialType.OTHER, nullable=False)
    
    # File Information
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)  # Path to stored file
    file_size = Column(Integer, nullable=False)  # Size in bytes
    mime_type = Column(String(100), nullable=True)
    
    # Course Association
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Vector Store Reference
    vector_store_id = Column(String(255), nullable=True)  # ChromaDB collection/document ID
    is_indexed = Column(Integer, default=0, nullable=False)  # Boolean: 0 = not indexed, 1 = indexed
    
    # Relationships
    course = relationship("Course", back_populates="materials")
    
    def __repr__(self):
        return f"<Material(id={self.id}, title={self.title}, type={self.material_type}, course_id={self.course_id})>"
