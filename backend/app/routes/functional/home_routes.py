from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.home_controller import HomeController

router = APIRouter()
controller = HomeController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_home_family(request: FunctionalSkillsRequest):
    """
    Get home & family situations functional skills for a specific language.
    """
    try:
        result = await controller.get_home_family(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


