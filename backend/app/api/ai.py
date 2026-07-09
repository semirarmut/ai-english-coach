from fastapi import APIRouter

from app.schemas.ai import (
    ExplainWordRequest,
    ExplainWordResponse,
)
from app.services.ai_service import AIService

router = APIRouter(
    prefix="/api/v1/ai",
    tags=["AI"],
)


@router.post(
    "/explain",
    response_model=ExplainWordResponse,
)
async def explain_word(request: ExplainWordRequest):

    return await AIService.explain_word(
        request.word,
        request.level,
    )