"""
API Client for communication with backend.
"""

import os
import requests
from typing import Dict, List, Optional, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class APIClient:
    """
    Client for interacting with the backend API.
    """
    
    def __init__(self):
        self.base_url = os.getenv("BACKEND_API_URL", "http://localhost:8000")
        self.api_prefix = "/api/v1"
        self.timeout = 30
    
    def _get_url(self, endpoint: str) -> str:
        """Build full URL for endpoint."""
        if not endpoint.startswith("/"):
            endpoint = f"/{endpoint}"
        return f"{self.base_url}{self.api_prefix}{endpoint}"
    
    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """Handle API response."""
        try:
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            error_detail = response.json().get("detail", str(e))
            raise Exception(f"API Error: {error_detail}")
        except Exception as e:
            raise Exception(f"Request failed: {str(e)}")
    
    # =========================================================================
    # HEALTH CHECK
    # =========================================================================
    
    def health_check(self) -> Dict[str, Any]:
        """Check API health."""
        response = requests.get(f"{self.base_url}/health", timeout=self.timeout)
        return self._handle_response(response)
    
    # =========================================================================
    # COURSES
    # =========================================================================
    
    def get_courses(self) -> List[Dict[str, Any]]:
        """Get all courses."""
        url = self._get_url("/courses")
        response = requests.get(url, timeout=self.timeout)
        return self._handle_response(response)
    
    def get_course(self, course_id: int) -> Dict[str, Any]:
        """Get course by ID."""
        url = self._get_url(f"/courses/{course_id}")
        response = requests.get(url, timeout=self.timeout)
        return self._handle_response(response)
    
    def create_course(self, course_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new course."""
        url = self._get_url("/courses")
        response = requests.post(url, json=course_data, timeout=self.timeout)
        return self._handle_response(response)
    
    # =========================================================================
    # ASSIGNMENTS
    # =========================================================================
    
    def get_assignments(self, course_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get assignments, optionally filtered by course."""
        url = self._get_url("/assignments")
        params = {"course_id": course_id} if course_id else {}
        response = requests.get(url, params=params, timeout=self.timeout)
        return self._handle_response(response)
    
    def create_assignment(self, assignment_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new assignment."""
        url = self._get_url("/assignments")
        response = requests.post(url, json=assignment_data, timeout=self.timeout)
        return self._handle_response(response)
    
    # =========================================================================
    # MATERIALS
    # =========================================================================
    
    def upload_material(self, file_path: str, course_id: int, 
                       material_type: str = "pdf") -> Dict[str, Any]:
        """Upload course material."""
        url = self._get_url("/materials")
        
        with open(file_path, "rb") as f:
            files = {"file": f}
            data = {
                "course_id": course_id,
                "material_type": material_type
            }
            response = requests.post(url, files=files, data=data, timeout=self.timeout)
        
        return self._handle_response(response)
    
    # =========================================================================
    # SUBMISSIONS
    # =========================================================================
    
    def get_submissions(self, assignment_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get submissions, optionally filtered by assignment."""
        url = self._get_url("/submissions")
        params = {"assignment_id": assignment_id} if assignment_id else {}
        response = requests.get(url, params=params, timeout=self.timeout)
        return self._handle_response(response)
    
    def create_submission(self, submission_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new submission."""
        url = self._get_url("/submissions")
        response = requests.post(url, json=submission_data, timeout=self.timeout)
        return self._handle_response(response)
    
    # =========================================================================
    # GRADING
    # =========================================================================
    
    def grade_submission(self, submission_id: int, use_rag: bool = True) -> Dict[str, Any]:
        """Grade a submission."""
        url = self._get_url("/grading/grade")
        data = {
            "submission_id": submission_id,
            "use_rag": use_rag
        }
        response = requests.post(url, json=data, timeout=60)  # Longer timeout for grading
        return self._handle_response(response)
    
    def batch_grade(self, assignment_id: int) -> Dict[str, Any]:
        """Grade all submissions for an assignment."""
        url = self._get_url("/grading/batch")
        data = {"assignment_id": assignment_id}
        response = requests.post(url, json=data, timeout=120)  # Longer timeout for batch
        return self._handle_response(response)


# Singleton instance
api_client = APIClient()
