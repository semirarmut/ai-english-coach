import json

import google.genai as genai

from app.ai.providers.base import AIProvider
from app.core.settings import settings


class GeminiProvider(AIProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

    def generate(self, prompt: str) -> dict:

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        print("========== GEMINI RESPONSE ==========")
        print(response.text)
        print("=====================================")

        text = (response.text or "").strip()

        if text.startswith("```json"):
            text = text.removeprefix("```json").strip()

        if text.startswith("```"):
            text = text.removeprefix("```").strip()

        if text.endswith("```"):
            text = text.removesuffix("```").strip()

        return json.loads(text)

        try:
            return json.loads(response.text or "{}")
        except json.JSONDecodeError:
            raise ValueError(
                f"Gemini returned invalid JSON:\n{response.text}"
            )
