from fastapi import APIRouter

from ..schemas.word import WordResponse
from ..services.word_service import WordService

router = APIRouter(
    prefix="/api/v1/words",
    tags=["Words"],
)


@router.get("/today", response_model=WordResponse)
async def get_today_word() -> WordResponse:
    return WordService.get_today_word()