from pydantic import BaseModel


class WordResponse(BaseModel):
    id: int
    word: str
    phonetic: str
    meaning: str
    example: str
    difficulty: str