from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.technology_controller import TechnologyController

router = APIRouter()
controller = TechnologyController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_technology_online(request: FunctionalSkillsRequest):
    """
    Get technology & online communication functional skills for a specific language.
    """
    try:
        result = await controller.get_technology_online(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


