from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.shopping_controller import ShoppingController

router = APIRouter()
controller = ShoppingController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_shopping_payments(request: FunctionalSkillsRequest):
    """
    Get shopping & payments functional skills for a specific language.
    """
    try:
        result = await controller.get_shopping_payments(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


