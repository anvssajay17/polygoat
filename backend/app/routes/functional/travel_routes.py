from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.travel_controller import TravelController

router = APIRouter()
controller = TravelController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_travel_transportation(request: FunctionalSkillsRequest):
    """
    Get travel & transportation functional skills for a specific language.
    """
    try:
        result = await controller.get_travel_transportation(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


