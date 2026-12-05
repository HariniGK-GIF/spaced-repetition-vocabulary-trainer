from pydantic import BaseModel, Field
from datetime import datetime


class WordCreate(BaseModel):
    word: str
    definition: str
    language: str


class WordResponse(BaseModel):
    id: int
    word: str
    definition: str
    language: str
    next_review: datetime

    class Config:
        from_attributes = True


class ReviewCreate(BaseModel):
    score: int = Field(ge=0, le=5)