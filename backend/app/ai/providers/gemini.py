import json
import os

import google.genai as genai

from app.ai.providers.base import AIProvider


class GeminiProvider(AIProvider):
    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    async def explain_word(self, word: str, level: str):
        prompt = f"""
        You are an English teacher.

        Explain the word "{word}" for a CEFR {level} learner.

        Return ONLY valid JSON.

        The JSON format must be:

        {{
        "definition": "...",
        "simple_explanation": "...",
        "examples": [
            "...",
            "...",
            "..."
        ],
        "common_mistakes": [
            "...",
            "..."
        ]
        }}
        """

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return json.loads(response.text or "{}")