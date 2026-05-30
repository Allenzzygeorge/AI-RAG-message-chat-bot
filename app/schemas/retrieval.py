from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


class RetrievalQuery(BaseModel):
    query: str = Field(min_length=1)
    bot_id: UUID | None = None
    top_k: int = Field(default=8, ge=1, le=50)


class RetrievalPlanRead(BaseModel):
    conversation_id: UUID
    bot_id: UUID | None
    query: str
    intent: str
    stages: list[str]
    filters: dict[str, Any]
    candidate_file_count: int
    notes: list[str]
