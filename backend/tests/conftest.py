from collections.abc import AsyncGenerator
from pathlib import Path
from uuid import UUID
import os

import pytest
import pytest_asyncio
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import models
from app.database.base import Base


_ = (models.User, models.UserWordProgress, models.Word)

loaded = load_dotenv(
    Path(__file__).resolve().parents[1] / ".env.test"
)

if not loaded:
    raise RuntimeError("Could not load .env.test file.")

@pytest.fixture(scope="session")
def test_database_url() -> str:
    database_url = os.getenv("TEST_DATABASE_URL")

    if not database_url:
        raise RuntimeError("TEST_DATABASE_URL is not configured.")

    return database_url


@pytest_asyncio.fixture(scope="function", loop_scope="function")
async def test_engine(
    test_database_url: str,
) -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(test_database_url)

    try:
        async with engine.connect():
            pass

        yield engine
    finally:
        await engine.dispose()


@pytest_asyncio.fixture(scope="function", loop_scope="function")
async def test_db(
    test_engine: AsyncEngine,
) -> AsyncGenerator[None, None]:
    async with test_engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    try:
        yield
    finally:
        async with test_engine.begin() as connection:
            await connection.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture(scope="function", loop_scope="function")
async def seeded_progress_data(
    test_db: None,
    test_engine: AsyncEngine,
) -> AsyncGenerator[dict[str, UUID], None]:
    async with AsyncSession(test_engine) as session:
        user = models.User(email="demo@englishcoach.local")

        words = [
            models.Word(
                word="achieve",
                phonetic="/əˈtʃiːv/",
                meaning="To successfully reach a goal.",
                example="She worked hard to achieve her goals.",
                category="verb",
                difficulty="B1",
            ),
            models.Word(
                word="accurate",
                phonetic="/ˈækjərət/",
                meaning="Correct and exact.",
                example="The information is accurate.",
                category="adjective",
                difficulty="B1",
            ),
            models.Word(
                word="opportunity",
                phonetic="/ˌɑːpərˈtuːnəti/",
                meaning="A chance to do something.",
                example="This is a great opportunity.",
                category="noun",
                difficulty="B1",
            ),
        ]

        session.add(user)
        session.add_all(words)

        await session.flush()

        user_id = user.id
        word_ids = [word.id for word in words]

        await session.commit()

        yield {
            "user_id": user_id,
            "word_id": word_ids[0],
            "second_word_id": word_ids[1],
            "third_word_id": word_ids[2],
        }
