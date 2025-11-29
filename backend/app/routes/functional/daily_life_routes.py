from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.daily_life_controller import DailyLifeController

router = APIRouter()
controller = DailyLifeController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_daily_life_communication(request: FunctionalSkillsRequest):
    """
    Get daily life communication functional skills for a specific language.
    """
    try:
        result = await controller.get_daily_life_communication(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


