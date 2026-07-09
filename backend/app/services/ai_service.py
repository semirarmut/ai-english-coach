import json

from google import genai

from app.core.settings import settings
from app.schemas.ai import ExplainWordResponse

client = genai.Client(api_key=settings.gemini_api_key)


class AIService:

    @staticmethod
    async def explain_word(
        word: str,
        level: str,
    ) -> ExplainWordResponse:

        prompt = f"""
        You are an experienced English teacher.

        Explain the English word "{word}" for a CEFR {level} learner.

        Return ONLY valid JSON.

        JSON schema:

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

        Do not include markdown.
        Do not include explanations outside the JSON.
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        data = json.loads(response.text or "{}")

        return ExplainWordResponse(**data)