import asyncio
import json
from pathlib import Path
from typing import TypedDict, cast

from sqlalchemy import select

from app.database.connection import AsyncSessionLocal
from app.database.models import User, Word


class WordData(TypedDict):
    word: str
    phonetic: str
    meaning: str
    example: str
    category: str
    difficulty: str


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "vocabulary"
    / "data"
    / "words.json"
)

DEMO_EMAIL = "demo@englishcoach.local"


def get_required_string(
    item: dict[object, object],
    key: str,
) -> str:
    value = item.get(key)

    if not isinstance(value, str):
        raise ValueError(f"Invalid or missing string field: {key}")

    return value


def parse_words(data: object) -> list[WordData]:
    if not isinstance(data, list):
        raise ValueError("Words JSON must contain a list.")

    raw_items = cast(list[object], data)
    words: list[WordData] = []

    for raw_item in raw_items:
        if not isinstance(raw_item, dict):
            raise ValueError("Each word entry must be a JSON object.")

        item = cast(dict[object, object], raw_item)

        words.append(
            {
                "word": get_required_string(item, "word"),
                "phonetic": get_required_string(item, "phonetic"),
                "meaning": get_required_string(item, "meaning"),
                "example": get_required_string(item, "example"),
                "category": get_required_string(item, "category"),
                "difficulty": get_required_string(item, "difficulty"),
            }
        )

    return words


async def seed_data() -> None:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        raw_data = cast(object, json.load(file))

    words_data = parse_words(raw_data)

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User).where(User.email == DEMO_EMAIL)
        )
        user = result.scalar_one_or_none()

        if user is None:
            user = User(email=DEMO_EMAIL)
            session.add(user)
            await session.flush()
            print(f"Demo user created: {DEMO_EMAIL}")
        else:
            print(f"Demo user already exists: {DEMO_EMAIL}")

        result = await session.execute(select(Word.word))
        existing_words: set[str] = set(result.scalars().all())

        new_words: list[Word] = []

        for item in words_data:
            word = item["word"].strip().lower()

            if word in existing_words:
                continue

            new_words.append(
                Word(
                    word=word,
                    phonetic=item["phonetic"].strip(),
                    meaning=item["meaning"].strip(),
                    example=item["example"].strip(),
                    category=item["category"].strip().lower(),
                    difficulty=item["difficulty"].strip().upper(),
                )
            )
            existing_words.add(word)

        if new_words:
            session.add_all(new_words)

        await session.commit()

        print(f"Total words in JSON: {len(words_data)}")
        print(f"New words inserted: {len(new_words)}")
        print(f"Already existing: {len(words_data) - len(new_words)}")


if __name__ == "__main__":
    asyncio.run(seed_data())
