from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.schemas.word import WordResponse
from app.vocabulary.service import WordService


router = APIRouter()
word_service = WordService()


@router.get("/today", response_model=WordResponse)
async def get_today_word(
    db: AsyncSession = Depends(get_db),
):
    try:
        return await word_service.get_today_word(db)
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error