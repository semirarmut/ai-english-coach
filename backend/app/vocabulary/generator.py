import json
from pathlib import Path
from typing import cast

from app.ai.prompts import generate_words_prompt
from app.ai.providers.base import AIProvider
from app.ai.providers.gemini import GeminiProvider
from app.schemas.word import GeneratedWord


DATA_FILE = Path(__file__).parent / "data" / "words.json"


class WordGenerator:
    def __init__(self) -> None:
        self.provider: AIProvider = GeminiProvider()

    async def generate_batch(
        self,
        count: int = 25,
        level: str = "B1",
    ) -> list[GeneratedWord]:
        prompt = generate_words_prompt(count, level)

        data = await self.provider.generate(prompt)

        raw_words = data.get("words")

        if not isinstance(raw_words, list):
            raise ValueError("AI response must contain a words list.")

        words_data = cast(list[object], raw_words)

        return [
            GeneratedWord.model_validate(item)
            for item in words_data
        ]

    def save_words(self, words: list[GeneratedWord]) -> None:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        temp_file = DATA_FILE.with_suffix(".tmp")

        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(
                [word.model_dump() for word in words],
                file,
                indent=4,
                ensure_ascii=False,
            )

        _ = temp_file.replace(DATA_FILE)

    async def generate_words(
        self,
        total: int = 100,
        batch_size: int = 25,
        level: str = "B1",
    ) -> list[GeneratedWord]:
        words: list[GeneratedWord] = []
        existing_words: set[str] = set()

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