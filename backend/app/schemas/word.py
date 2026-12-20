from pydantic import BaseModel


class WordResponse(BaseModel):
    word: str
    phonetic: str
    meaning: str
    example: str
    category: str
    difficulty: str