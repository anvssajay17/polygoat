from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.food_controller import FoodController

router = APIRouter()
controller = FoodController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_food_dining(request: FunctionalSkillsRequest):
    """
    Get food & dining functional skills for a specific language.
    """
    try:
        result = await controller.get_food_dining(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


