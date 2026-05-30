import uuid
from collections.abc import Iterable
from typing import Any

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.conversation import Conversation, ConversationMember
from app.models.enums import ConversationType


class ConversationRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        conversation_type: ConversationType,
        title: str | None,
        created_by_user_id: uuid.UUID | None,
        metadata: dict[str, Any],
    ) -> Conversation:
        conversation = Conversation(
            conversation_type=conversation_type,
            title=title,
            created_by_user_id=created_by_user_id,
            metadata_=metadata,
        )
        self.session.add(conversation)
        await self.session.flush()
        return conversation

    async def add_user_member(
        self,
        conversation_id: uuid.UUID,
        user_id: uuid.UUID,
    ) -> ConversationMember:
        member = ConversationMember(conversation_id=conversation_id, user_id=user_id)
        self.session.add(member)
        await self.session.flush()
        return member

    async def add_bot_member(
        self,
        conversation_id: uuid.UUID,
        bot_id: uuid.UUID,
    ) -> ConversationMember:
        member = ConversationMember(conversation_id=conversation_id, bot_id=bot_id)
        self.session.add(member)
        await self.session.flush()
        return member

    async def get(self, conversation_id: uuid.UUID) -> Conversation | None:
        return await self.session.get(Conversation, conversation_id)

    async def get_members(self, conversation_id: uuid.UUID) -> list[ConversationMember]:
        result = await self.session.scalars(
            select(ConversationMember)
            .where(ConversationMember.conversation_id == conversation_id)
            .order_by(ConversationMember.created_at.asc())
        )
        return list(result)

    async def list(
        self,
        *,
        user_id: uuid.UUID | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Conversation]:
        stmt: Select[tuple[Conversation]] = select(Conversation)
        if user_id is not None:
            stmt = stmt.join(
                ConversationMember,
                ConversationMember.conversation_id == Conversation.id,
            ).where(ConversationMember.user_id == user_id)
        result = await self.session.scalars(
            stmt.order_by(Conversation.created_at.desc()).limit(limit).offset(offset)
        )
        return list(result)

    async def member_exists(
        self,
        *,
        conversation_id: uuid.UUID,
        user_id: uuid.UUID | None = None,
        bot_id: uuid.UUID | None = None,
    ) -> bool:
        stmt = select(ConversationMember.id).where(
            ConversationMember.conversation_id == conversation_id
        )
        if user_id is not None:
            stmt = stmt.where(ConversationMember.user_id == user_id)
        elif bot_id is not None:
            stmt = stmt.where(ConversationMember.bot_id == bot_id)
        else:
            return False
        result = await self.session.scalar(stmt)
        return result is not None

    async def existing_bot_members(
        self,
        *,
        conversation_id: uuid.UUID,
        bot_ids: Iterable[uuid.UUID],
    ) -> set[uuid.UUID]:
        bot_id_list = list(bot_ids)
        if not bot_id_list:
            return set()
        result = await self.session.scalars(
            select(ConversationMember.bot_id).where(
                ConversationMember.conversation_id == conversation_id,
                ConversationMember.bot_id.in_(bot_id_list),
            )
        )
        return {bot_id for bot_id in result if bot_id is not None}
