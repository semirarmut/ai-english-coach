from pydantic import BaseModel


class ExplainWordRequest(BaseModel):
    word: str
    level: str = "B1"


class ExplainWordResponse(BaseModel):
    definition: str
    simple_explanation: str
    pronunciation_tip: str
    memory_trick: str
    synonyms: list[str]
    antonyms: list[str]
    examples: list[str]
    common_mistakes: list[str]
    mini_quiz: str
    challenge: str
