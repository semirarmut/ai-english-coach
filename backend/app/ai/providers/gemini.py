import json
from collections.abc import Callable, Coroutine
from typing import cast, override

import google.genai as genai
from google.genai.types import GenerateContentResponse

from app.ai.providers.base import AIProvider
from app.core.settings import settings


GenerateContentCallable = Callable[
    ...,
    Coroutine[object, object, GenerateContentResponse],
]


class GeminiProvider(AIProvider):

    def __init__(self) -> None:
        self.client: genai.Client = genai.Client(
            api_key=settings.gemini_api_key
        )

    @override
    async def generate(self, prompt: str) -> dict[str, object]:
        generate_content = cast(
            GenerateContentCallable,
            self.client.aio.models.generate_content,
        )

        response = await generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
            },
        )

        response_text = (response.text or "").strip()

        if response_text.startswith("```json"):
            response_text = response_text.removeprefix("```json").strip()

        if response_text.startswith("```"):
            response_text = response_text.removeprefix("```").strip()

        if response_text.endswith("```"):
            response_text = response_text.removesuffix("```").strip()

        parsed_data = cast(object, json.loads(response_text))

        if not isinstance(parsed_data, dict):
            raise ValueError("Gemini response must be a JSON object.")

        return cast(dict[str, object], parsed_data)
