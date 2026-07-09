from pydantic import BaseModel


class ExplainWordRequest(BaseModel):
    word: str
    level: str = "B1"


class ExplainWordResponse(BaseModel):
    definition: str
    simple_explanation: str
    examples: list[str]
    common_mistakes: list[str]