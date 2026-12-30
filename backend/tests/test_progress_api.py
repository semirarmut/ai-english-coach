
from collections.abc import AsyncGenerator
from uuid import UUID

import pytest
import pytest_asyncio
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession

from app.database.connection import get_db
from app.main import app


@pytest_asyncio.fixture(scope="function", loop_scope="function")
async def api_client(
    test_engine: AsyncEngine,
) -> AsyncGenerator[AsyncClient, None]:
    async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
        async with AsyncSession(test_engine) as session:
            yield session

    application: FastAPI = app
    application.dependency_overrides[get_db] = override_get_db

    try:
        async with AsyncClient(
            transport=ASGITransport(app=application),
            base_url="http://test",
        ) as client:
            yield client
    finally:
        application.dependency_overrides.pop(get_db, None)


@pytest.mark.asyncio
async def test_save_word_progress(
    api_client: AsyncClient,
    seeded_progress_data: dict[str, UUID],
) -> None:
    response = await api_client.post(
        f"/api/v1/progress/{seeded_progress_data['word_id']}",
        json={"status": "learned"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "learned"
    assert response.json()["word_id"] == str(
        seeded_progress_data["word_id"]
    )


@pytest.mark.asyncio
async def test_get_learned_words(
    api_client: AsyncClient,
    seeded_progress_data: dict[str, UUID],
) -> None:
    _ = await api_client.post(
        f"/api/v1/progress/{seeded_progress_data['word_id']}",
        json={"status": "learned"},
    )

    response = await api_client.get("/api/v1/progress/learned")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["word"] == "achieve"


@pytest.mark.asyncio
async def test_get_review_words(
    api_client: AsyncClient,
    seeded_progress_data: dict[str, UUID],
) -> None:
    _ = await api_client.post(
        f"/api/v1/progress/{seeded_progress_data['second_word_id']}",
        json={"status": "review"},
    )

    response = await api_client.get("/api/v1/progress/review")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["word"] == "accurate"


@pytest.mark.asyncio
async def test_get_progress_summary(
    api_client: AsyncClient,
    seeded_progress_data: dict[str, UUID],
) -> None:
    _ = await api_client.post(
        f"/api/v1/progress/{seeded_progress_data['word_id']}",
        json={"status": "learned"},
    )
    _ = await api_client.post(
        f"/api/v1/progress/{seeded_progress_data['second_word_id']}",
        json={"status": "review"},
    )

    response = await api_client.get("/api/v1/progress/summary")

    assert response.status_code == 200
    assert response.json() == {
        "total_words": 3,
        "learned_words": 1,
        "review_words": 1,
        "not_started_words": 1,
    }


@pytest.mark.asyncio
async def test_save_word_progress_returns_404_for_unknown_word(
    api_client: AsyncClient,
    seeded_progress_data: dict[str, UUID],
) -> None:
    unknown_word_id = UUID(int=0)

    response = await api_client.post(
        f"/api/v1/progress/{unknown_word_id}",
        json={"status": "learned"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Word not found."

