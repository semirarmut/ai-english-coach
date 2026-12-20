import asyncio
import google.genai as genai

from app.core.settings import settings


async def main():
    client = genai.Client(
        api_key=settings.gemini_api_key
    )

    print("Available Gemini models:")

    async for model in await client.aio.models.list():
        if model.name and "gemini-3.8-flash" in model.name:
            print(model.name)

    print("\nTesting generation...")

    response = await client.aio.models.generate_content(
        model="gemini-3.8-flash",
        contents="Say hello in one sentence."
    )

    print(response.text)


if __name__ == "__main__":
    asyncio.run(main())