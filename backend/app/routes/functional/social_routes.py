from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.social_controller import SocialController

router = APIRouter()
controller = SocialController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_social_relationship(request: FunctionalSkillsRequest):
    """
    Get social & relationship conversations functional skills for a specific language.
    """
    try:
        result = await controller.get_social_relationship(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


