from typing import Any

from fastapi.testclient import TestClient
from httpx import Response

from app.main import app

client = TestClient(app)


def test_health_check() -> None:
    response: Response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root() -> None:
    response: Response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to AI English Coach API 🚀"
    }