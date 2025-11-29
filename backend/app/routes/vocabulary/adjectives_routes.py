from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.adjectives_controller import AdjectivesController

router = APIRouter()
controller = AdjectivesController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_adjectives(request: VocabularyRequest):
    """
    Get adjectives vocabulary for a specific language.
    """
    try:
        result = await controller.get_adjectives(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


