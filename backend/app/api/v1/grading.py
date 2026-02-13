"""
Grading API endpoints.
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel
from loguru import logger

from app.db.session import get_db
from app.services.grading import grading_service


router = APIRouter()


# Request schema
class GradeSubmissionRequest(BaseModel):
    """Request to grade a submission."""
    submission_id: int
    use_rag: bool = True
    custom_instructions: Optional[str] = None


@router.post("/grade")
async def grade_submission(
    request: GradeSubmissionRequest,
    db: Session = Depends(get_db)
):
    """
    Grade a student submission using AI.
    
    This endpoint:
    1. Retrieves relevant context from course materials (RAG)
    2. Gets assignment rubric and grading instructions
    3. Sends to Gemini for grading
    4. Saves grade and feedback to database
    """
    try:
        logger.info(f"Grading request for submission {request.submission_id}")
        
        # Grade the submission
        result = grading_service.grade_submission(
            submission_id=request.submission_id,
            db=db,
            use_rag=request.use_rag,
            custom_instructions=request.custom_instructions
        )
        
        return {
            "success": True,
            "message": "Submission graded successfully",
            "result": result
        }
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=404, detail=str(e))
    
    except Exception as e:
        logger.error(f"Error grading submission: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error grading submission: {str(e)}")


@router.get("/grade/{submission_id}")
async def get_grade(submission_id: int, db: Session = Depends(get_db)):
    """
    Get grade for a submission.
    """
    from app.models import Grade
    
    grade = db.query(Grade).filter(Grade.submission_id == submission_id).first()
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    
    return {
        "id": grade.id,
        "submission_id": grade.submission_id,
        "score": grade.score,
        "max_score": grade.max_score,
        "percentage": grade.percentage,
        "letter_grade": grade.letter_grade,
        "summary": grade.summary,
        "strengths": grade.strengths,
        "weaknesses": grade.weaknesses,
        "suggestions": grade.suggestions,
        "ai_confidence": grade.ai_confidence,
        "created_at": grade.created_at
    }
