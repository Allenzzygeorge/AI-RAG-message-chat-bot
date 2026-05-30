from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field

from app.models.enums import ConversationType
from app.schemas.common import TimestampedModel, metadata_field


class ConversationCreate(BaseModel):
    conversation_type: ConversationType
    title: str | None = Field(default=None, max_length=160)
    created_by_user_id: UUID | None = None
    user_member_ids: list[UUID] = Field(default_factory=list)
    bot_member_ids: list[UUID] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class ConversationMemberRead(TimestampedModel):
    conversation_id: UUID
    user_id: UUID | None
    bot_id: UUID | None


class ConversationRead(TimestampedModel):
    conversation_type: ConversationType
    title: str | None
    created_by_user_id: UUID | None
    metadata: dict[str, Any] = metadata_field()


class ConversationWithMembers(ConversationRead):
    members: list[ConversationMemberRead]
