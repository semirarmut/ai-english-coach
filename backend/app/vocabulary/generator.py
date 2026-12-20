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

    async def generate_words(
        self,
        total: int = 100,
        batch_size: int = 25,
        level: str = "B1",
    ) -> list[WordResponse]:

        words = []
        existing_words = set()

        for _ in range(total // batch_size):

            batch = await self.generate_batch(
                count=batch_size,
                level=level,
            )

            for item in batch:
                normalized = item.word.strip().lower()

                if normalized not in existing_words and len(words) < total:
                    existing_words.add(normalized)
                    words.append(item)

        DATA_FILE.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(
                [word.model_dump() for word in words],
                file,
                indent=4,
                ensure_ascii=False,
            )

        return words