from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.prepositions_controller import PrepositionsController

router = APIRouter()
controller = PrepositionsController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_prepositions(request: VocabularyRequest):
    """
    Get prepositions vocabulary for a specific language.
    """
    try:
        result = await controller.get_prepositions(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


