from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.vocabulary.pronouns_controller import PronounsController
from app.utils.logger import get_logger

router = APIRouter()
controller = PronounsController()
logger = get_logger(__name__)

class VocabularyRequest(BaseModel):
    language: str

@router.post("/")
async def get_pronouns(request: VocabularyRequest):
    """
    Get pronouns vocabulary for a specific language.
    """
    try:
        logger.info(f"Received request for pronouns in language: {request.language}")
        result = await controller.get_pronouns(language=request.language)
        logger.info(f"Successfully generated pronouns for {request.language}")
        return result
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except ValueError as e:
        logger.error(f"ValueError in get_pronouns: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e) if str(e) else "Invalid request")
    except Exception as e:
        error_msg = str(e) if str(e) else f"{type(e).__name__}: {repr(e)}"
        logger.error(f"Unexpected error in get_pronouns: {error_msg}", exc_info=True)
        raise HTTPException(
            status_code=500, 
            detail=f"Internal server error: {error_msg}"
        )


