from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field, model_validator

from app.models.enums import MessageSenderRole
from app.schemas.common import TimestampedModel, metadata_field


class MessageCreate(BaseModel):
    sender_user_id: UUID | None = None
    sender_bot_id: UUID | None = None
    body: str = Field(min_length=1)
    reply_to_message_id: UUID | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def exactly_one_sender(self) -> "MessageCreate":
        if bool(self.sender_user_id) == bool(self.sender_bot_id):
            msg = "Exactly one of sender_user_id or sender_bot_id is required."
            raise ValueError(msg)
        return self


class SystemMessageCreate(BaseModel):
    body: str = Field(min_length=1)
    metadata: dict[str, Any] = Field(default_factory=dict)


class MessageRead(TimestampedModel):
    conversation_id: UUID
    sender_role: MessageSenderRole
    sender_user_id: UUID | None
    sender_bot_id: UUID | None
    reply_to_message_id: UUID | None
    body: str
    metadata: dict[str, Any] = metadata_field()
