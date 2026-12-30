
from uuid import UUID, uuid4

import pytest
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine

from app.database.models import UserWordProgress
from app.services.progress_service import (
    DEMO_EMAIL,
    get_demo_user_id,
    get_progress_summary,
    get_words_by_status,
    update_word_progress,
)


@pytest.mark.asyncio
async def test_update_word_progress_creates_record(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as db:
        progress = await update_word_progress(
            db,
            seeded_progress_data["word_id"],
            "learned",
        )

        assert progress.word_id == seeded_progress_data["word_id"]
        assert progress.status == "learned"


@pytest.mark.asyncio
async def test_update_word_progress_updates_existing_record(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as db:
        first_progress = await update_word_progress(
            db,
            seeded_progress_data["word_id"],
            "review",
        )

        second_progress = await update_word_progress(
            db,
            seeded_progress_data["word_id"],
            "learned",
        )

        result = await db.execute(
            select(func.count())
            .select_from(UserWordProgress)
        )

        record_count = result.scalar_one()

        assert first_progress.id == second_progress.id
        assert second_progress.status == "learned"
        assert record_count == 1


@pytest.mark.asyncio
async def test_update_word_progress_raises_when_word_not_found(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as db:
        with pytest.raises(ValueError, match="Word not found."):
            _ = await update_word_progress(db, uuid4(), "learned")


@pytest.mark.asyncio
async def test_get_demo_user_id_raises_when_user_not_found(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as db:
        from app.database.models import User

        user = await db.scalar(
            select(User).where(User.email == DEMO_EMAIL)
        )

        assert user is not None

        await db.delete(user)
        await db.commit()

        with pytest.raises(ValueError, match="Demo user not found."):
            _ = await get_demo_user_id(db)


@pytest.mark.asyncio
async def test_get_words_by_status(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as session:
        _ = await update_word_progress(
            session,
            seeded_progress_data["word_id"],
            "learned",
        )
        _ = await update_word_progress(
            session,
            seeded_progress_data["second_word_id"],
            "review",
        )

        learned_words = await get_words_by_status(session, "learned")

    assert len(learned_words) == 1
    assert learned_words[0].word == "achieve"


@pytest.mark.asyncio
async def test_get_progress_summary(
    test_engine: AsyncEngine,
    seeded_progress_data: dict[str, UUID],
) -> None:
    async with AsyncSession(test_engine) as session:
        _ = await update_word_progress(
            session,
            seeded_progress_data["word_id"],
            "learned",
        )
        _ = await update_word_progress(
            session,
            seeded_progress_data["second_word_id"],
            "review",
        )

        summary = await get_progress_summary(session)

    assert summary == {
        "total_words": 3,
        "learned_words": 1,
        "review_words": 1,
        "not_started_words": 1,
    }
