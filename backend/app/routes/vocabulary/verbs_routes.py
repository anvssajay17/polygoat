from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.verbs_controller import VerbsController

router = APIRouter()
controller = VerbsController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_verbs(request: VocabularyRequest):
    """
    Get verbs vocabulary for a specific language.
    """
    try:
        result = await controller.get_verbs(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


