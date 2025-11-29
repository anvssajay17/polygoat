from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.articles_controller import ArticlesController

router = APIRouter()
controller = ArticlesController()

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_articles(request: VocabularyRequest):
    """
    Get articles & determiners vocabulary for a specific language.
    """
    try:
        result = await controller.get_articles(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


