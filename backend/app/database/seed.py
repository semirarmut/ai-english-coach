
import asyncio
import json
from pathlib import Path

from sqlalchemy import select

from app.database.connection import AsyncSessionLocal
from app.database.models import User, Word


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "vocabulary"
    / "data"
    / "words.json"
)

DEMO_EMAIL = "demo@englishcoach.local"


async def seed_data() -> None:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        words_data = json.load(file)

    async with AsyncSessionLocal() as session:
        # Create demo user if it doesn't exist.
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

        # Insert words if they don't exist.
        result = await session.execute(select(Word.word))
        existing_words = set(result.scalars().all())

        new_words = []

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
