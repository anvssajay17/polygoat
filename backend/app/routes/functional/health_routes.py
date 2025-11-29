from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.health_controller import HealthController

router = APIRouter()
controller = HealthController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_health_emergencies(request: FunctionalSkillsRequest):
    """
    Get health & emergencies functional skills for a specific language.
    """
    try:
        result = await controller.get_health_emergencies(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


