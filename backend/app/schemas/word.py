import uuid
from typing import ClassVar

from pydantic import BaseModel, ConfigDict


class GeneratedWord(BaseModel):
    word: str
    phonetic: str
    meaning: str
    example: str
    category: str
    difficulty: str


class WordResponse(BaseModel):
    id: uuid.UUID
    word: str
    phonetic: str
    meaning: str
    example: str
    category: str
    difficulty: str

    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)