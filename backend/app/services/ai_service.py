from app.ai.prompts import explain_word_prompt
from app.ai.providers.gemini import GeminiProvider
from app.schemas.ai import ExplainWordResponse


class AIService:

    provider = GeminiProvider()

    @staticmethod
    async def explain_word(word: str, level: str):

        prompt = explain_word_prompt(word, level)

        data = AIService.provider.generate(prompt)

        return ExplainWordResponse(**data)