from app.ai.prompts import explain_word_prompt, check_sentence_prompt
from app.ai.providers.gemini import GeminiProvider
from app.schemas.ai import ExplainWordResponse, CheckSentenceResponse


class AIService:

    provider = GeminiProvider()

    @staticmethod
    async def explain_word(word: str, level: str) -> ExplainWordResponse:

        prompt = explain_word_prompt(word, level)

        data = await AIService.provider.generate(prompt)

        return ExplainWordResponse(**data)
    
    @staticmethod
    async def check_sentence(word: str, sentence: str, level: str):
        prompt = check_sentence_prompt(word, sentence, level)

        data = await AIService.provider.generate(prompt)

        return CheckSentenceResponse(**data)