from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.adverbs_controller import AdverbsController

router = APIRouter()
controller = AdverbsController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_adverbs(request: VocabularyRequest):
    """
    Get adverbs vocabulary for a specific language.
    """
    try:
        result = await controller.get_adverbs(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


