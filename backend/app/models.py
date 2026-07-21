from typing import Any

from pydantic import AliasChoices, BaseModel, Field


class ChatRequest(BaseModel):
    # Accept the frontend's `question` and the common Swagger/example `message` shape.
    question: str = Field(min_length=1, max_length=4000, validation_alias=AliasChoices("question", "message"))


class ChatResponse(BaseModel):
    answer: str
    metrics: dict[str, Any]
    data_quality_notes: list[str]
    cached: bool


class BoardSummary(BaseModel):
    id: str
    name: str
    item_count: int


class RefreshResponse(BaseModel):
    refreshed: bool
    boards: list[BoardSummary]
