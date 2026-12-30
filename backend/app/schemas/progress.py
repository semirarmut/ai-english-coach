from datetime import datetime
from typing import Literal
import uuid
from typing import ClassVar

from pydantic import BaseModel, ConfigDict


class ProgressCreate(BaseModel):
    status: Literal["learned", "review"]


class ProgressResponse(BaseModel):
    word_id: uuid.UUID
    status: Literal["learned", "review"]
    updated_at: datetime

    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)


class ProgressSummaryResponse(BaseModel):
    total_words: int
    learned_words: int
    review_words: int
    not_started_words: int