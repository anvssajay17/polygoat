from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.education_controller import EducationController

router = APIRouter(prefix="/api/functional/education")
controller = EducationController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_education_learning(request: FunctionalSkillsRequest):
    """
    Get education & learning functional skills for a specific language.
    """
    try:
        result = await controller.get_education_learning(request.language)
        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
