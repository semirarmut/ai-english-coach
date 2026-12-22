from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Word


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