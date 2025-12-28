from fastapi import APIRouter
from app.models.request import ContextInput
from app.models.response import ContextOutput
from app.services.matcher_service import find_best_detail

router = APIRouter()


@router.post("/match-detail", response_model=ContextOutput)
def match_detail(context: ContextInput):
    return find_best_detail(context.dict())
