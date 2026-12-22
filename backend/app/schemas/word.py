import uuid

from pydantic import BaseModel, ConfigDict


class WordResponse(BaseModel):
    id: uuid.UUID
    word: str
    phonetic: str
    meaning: str
    example: str
    category: str
    difficulty: str

    model_config = ConfigDict(from_attributes=True)