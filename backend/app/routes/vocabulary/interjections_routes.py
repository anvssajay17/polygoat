from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.interjections_controller import InterjectionsController

router = APIRouter()
controller = InterjectionsController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_interjections(request: VocabularyRequest):
    """
    Get interjections vocabulary for a specific language.
    """
    try:
        result = await controller.get_interjections(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


