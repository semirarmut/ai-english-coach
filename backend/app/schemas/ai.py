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


class CheckSentenceRequest(BaseModel):
    word: str
    sentence: str
    level: str = "B1"


class FeedbackScores(BaseModel):
    grammar: int
    vocabulary: int
    naturalness: int


class CheckSentenceResponse(BaseModel):
    scores: FeedbackScores
    corrected_sentence: str
    explanation: str
    encouragement: str
