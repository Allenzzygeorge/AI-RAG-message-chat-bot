from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field

from app.models.enums import BotKind
from app.schemas.common import JsonDict, TimestampedModel


class BotCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    system_prompt: str = Field(min_length=1)
    description: str = ""
    category: str = "general"
    avatar_url: str | None = None
    owner_user_id: UUID | None = None
    kind: BotKind = BotKind.CUSTOM
    ai_config: JsonDict = Field(default_factory=dict)


class BotRead(TimestampedModel):
    owner_user_id: UUID | None
    kind: BotKind
    name: str
    avatar_url: str | None
    description: str
    system_prompt: str
    category: str
    ai_config: dict[str, Any]
