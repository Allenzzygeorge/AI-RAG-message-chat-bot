import uuid
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import MessageSenderRole
from app.models.message import Message


class MessageRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        conversation_id: uuid.UUID,
        sender_role: MessageSenderRole,
        body: str,
        sender_user_id: uuid.UUID | None = None,
        sender_bot_id: uuid.UUID | None = None,
        reply_to_message_id: uuid.UUID | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> Message:
        message = Message(
            conversation_id=conversation_id,
            sender_role=sender_role,
            sender_user_id=sender_user_id,
            sender_bot_id=sender_bot_id,
            reply_to_message_id=reply_to_message_id,
            body=body,
            metadata_=metadata or {},
        )
        self.session.add(message)
        await self.session.flush()
        return message

    async def list_for_conversation(
        self,
        conversation_id: uuid.UUID,
        *,
        limit: int = 50,
        before_message_id: uuid.UUID | None = None,
    ) -> list[Message]:
        stmt = select(Message).where(Message.conversation_id == conversation_id)
        if before_message_id is not None:
            before_message = await self.session.get(Message, before_message_id)
            if before_message is not None:
                stmt = stmt.where(Message.created_at < before_message.created_at)
        result = await self.session.scalars(stmt.order_by(Message.created_at.desc()).limit(limit))
        return list(reversed(list(result)))
