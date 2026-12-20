import asyncio

from app.vocabulary.generator import WordGenerator


async def main():
    generator = WordGenerator()

    words = await generator.generate_words(
        total=25,
        batch_size=5,
        level="B1",
    )

    print(f"Generated {len(words)} words.")

    for word in words:
        print(word.word)


if __name__ == "__main__":
    asyncio.run(main())