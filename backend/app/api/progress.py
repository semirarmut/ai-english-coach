
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.schemas.progress import (
    ProgressCreate,
    ProgressResponse,
    ProgressSummaryResponse,
)
from app.schemas.word import WordResponse
from app.services.progress_service import (
    get_progress_summary,
    get_words_by_status,
    update_word_progress,
)

from app.database.models import UserWordProgress, Word


router = APIRouter()

DatabaseSession = Annotated[AsyncSession, Depends(get_db)]


@router.post("/{word_id}", response_model=ProgressResponse)
async def save_word_progress(
    word_id: UUID,
    payload: ProgressCreate,
    db: DatabaseSession,
) -> UserWordProgress:
    try:
        return await update_word_progress(
            db=db,
            word_id=word_id,
            status=payload.status,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error


@router.get("/learned", response_model=list[WordResponse])
async def get_learned_words(
    db: DatabaseSession,
) -> list[Word]:
    try:
        return await get_words_by_status(db=db, status="learned")
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error


@router.get("/review", response_model=list[WordResponse])
async def get_review_words(
    db: DatabaseSession,
) -> list[Word]:
    try:
        return await get_words_by_status(db=db, status="review")
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error


@router.get("/summary", response_model=ProgressSummaryResponse)
async def get_summary(
    db: DatabaseSession,
) -> dict[str, int]:
    try:
        return await get_progress_summary(db=db)
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error
