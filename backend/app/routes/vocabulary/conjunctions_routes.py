from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.conjunctions_controller import ConjunctionsController

router = APIRouter()
controller = ConjunctionsController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_conjunctions(request: VocabularyRequest):
    """
    Get conjunctions vocabulary for a specific language.
    """
    try:
        result = await controller.get_conjunctions(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


