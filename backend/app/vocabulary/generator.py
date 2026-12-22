
import json
from pathlib import Path

from app.ai.prompts import generate_words_prompt
from app.ai.providers.gemini import GeminiProvider
from app.schemas.word import WordResponse


DATA_FILE = Path(__file__).parent / "data" / "words.json"


class WordGenerator:

    def __init__(self):
        self.provider = GeminiProvider()

    async def generate_batch(
        self,
        count: int = 25,
        level: str = "B1",
    ) -> list[WordResponse]:

        prompt = generate_words_prompt(count, level)

        data = await self.provider.generate(prompt)

        return [
            WordResponse(**item)
            for item in data
        ]

    def save_words(self, words: list[WordResponse]) -> None:

        DATA_FILE.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        temp_file = DATA_FILE.with_suffix(".tmp")

        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(
                [word.model_dump() for word in words],
                file,
                indent=4,
                ensure_ascii=False,
            )

        temp_file.replace(DATA_FILE)

    async def generate_words(
        self,
        total: int = 100,
        batch_size: int = 25,
        level: str = "B1",
    ) -> list[WordResponse]:

        words = []
        existing_words = set()

        while len(words) < total:

            remaining = total - len(words)
            requested_count = min(batch_size, remaining)

            batch = await self.generate_batch(
                count=requested_count,
                level=level,
            )

            if not batch:
                break

            for item in batch:

                normalized = item.word.strip().lower()

                if normalized in existing_words:
                    continue

                existing_words.add(normalized)
                words.append(item)

                if len(words) >= total:
                    break

            self.save_words(words)

        return words
