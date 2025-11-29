# app/routes/functional/workplace_router.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.controllers.functional.workplace_controller import WorkplaceController

router = APIRouter()
controller = WorkplaceController()

class FunctionalSkillsRequest(BaseModel):
    language: str

@router.post("/")
async def get_workplace_office(request: FunctionalSkillsRequest):
    try:
        result = await controller.get_workplace_office(language=request.language)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
