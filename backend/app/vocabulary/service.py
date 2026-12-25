from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import User, UserWordProgress, Word
from app.services.progress_service import DEMO_EMAIL


class WordService:

    async def get_today_word(self, db: AsyncSession) -> Word:
        result = await db.execute(
            select(Word).order_by(Word.word)
        )

        words = list(result.scalars().all())

        if not words:
            raise ValueError("No words available.")

        today = date.today()
        index = today.toordinal() % len(words)

        return words[index]
    
    async def get_next_word(self, db: AsyncSession) -> Word | None:
        user_result = await db.execute(
            select(User.id).where(User.email == DEMO_EMAIL)
        )
        user_id = user_result.scalar_one_or_none()

        if user_id is None:
            raise ValueError("Demo user not found.")

        result = await db.execute(
            select(Word)
            .outerjoin(
                UserWordProgress,
                (Word.id == UserWordProgress.word_id)
                & (UserWordProgress.user_id == user_id),
            )
            .where(UserWordProgress.id.is_(None))
            .order_by(Word.word)
            .limit(1)
        )

        return result.scalar_one_or_none()