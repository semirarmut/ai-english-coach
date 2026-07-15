from fastapi import APIRouter

from app.schemas.ai import (
    ExplainWordRequest,
    ExplainWordResponse,
    CheckSentenceRequest,
    CheckSentenceResponse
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


@router.post(
    "/check-sentence",
    response_model=CheckSentenceResponse,
)
async def check_sentence(request: CheckSentenceRequest):

    return await AIService.check_sentence(
        request.word,
        request.sentence,
        request.level,
    )