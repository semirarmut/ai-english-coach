from fastapi import APIRouter, HTTPException

from app.schemas.word import WordResponse
from app.vocabulary.service import WordService


router = APIRouter()
word_service = WordService()


@router.get("/today", response_model=WordResponse)
def get_today_word():
    try:
        return word_service.get_today_word()
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )