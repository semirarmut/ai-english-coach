from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import User, Word, UserWordProgress


DEMO_EMAIL = "demo@englishcoach.local"


async def get_demo_user_id(db: AsyncSession) -> UUID:
    result = await db.execute(
        select(User.id).where(User.email == DEMO_EMAIL)
    )
    user_id = result.scalar_one_or_none()

    if user_id is None:
        raise ValueError("Demo user not found.")

    return user_id


async def update_word_progress(
    db: AsyncSession,
    word_id: UUID,
    status: str,
) -> UserWordProgress:
    user_id = await get_demo_user_id(db)

    # Check whether the word exists.
    word_result = await db.execute(
        select(Word.id).where(Word.id == word_id)
    )

    if word_result.scalar_one_or_none() is None:
        raise ValueError("Word not found.")

    # Insert a new progress record or update the existing one.
    statement = (
        insert(UserWordProgress)
        .values(
            user_id=user_id,
            word_id=word_id,
            status=status,
        )
        .on_conflict_do_update(
            index_elements=["user_id", "word_id"],
            set_={
                "status": status,
                "updated_at": func.now(),
            },
        )
        .returning(UserWordProgress)
    )

    result = await db.execute(statement)
    progress = result.scalar_one()

    await db.commit()
    await db.refresh(progress)

    return progress


async def get_words_by_status(
    db: AsyncSession,
    status: str,
) -> list[Word]:
    user_id = await get_demo_user_id(db)

    result = await db.execute(
        select(Word)
        .join(
            UserWordProgress,
            Word.id == UserWordProgress.word_id,
        )
        .where(
            UserWordProgress.user_id == user_id,
            UserWordProgress.status == status,
        )
        .order_by(Word.word)
    )

    return list(result.scalars().all())


async def get_progress_summary(db: AsyncSession) -> dict[str, int]:
    user_id = await get_demo_user_id(db)

    total_result = await db.execute(
        select(func.count()).select_from(Word)
    )
    total_words = total_result.scalar_one()

    progress_result = await db.execute(
        select(
            UserWordProgress.status,
            func.count(UserWordProgress.id),
        )
        .where(UserWordProgress.user_id == user_id)
        .group_by(UserWordProgress.status)
    )

    counts = {
        status: count
        for status, count in progress_result.all()
    }

    learned_words = counts.get("learned", 0)
    review_words = counts.get("review", 0)

    return {
        "total_words": total_words,
        "learned_words": learned_words,
        "review_words": review_words,
        "not_started_words": total_words - learned_words - review_words,
    }