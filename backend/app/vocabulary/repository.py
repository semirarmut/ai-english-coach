import json
from pathlib import Path

from app.schemas.word import WordResponse


DATA_FILE = Path(__file__).parent / "data" / "words.json"


class WordRepository:

    def get_all(self) -> list[WordResponse]:
        if not DATA_FILE.exists():
            return []

        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return [WordResponse(**item) for item in data]