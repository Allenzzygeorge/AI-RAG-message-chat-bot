import uuid

from app.models.conversation import Conversation, ConversationMember
from app.models.enums import ConversationType
from app.repositories.bots import BotRepository
from app.repositories.conversations import ConversationRepository
from app.repositories.users import UserRepository
from app.schemas.conversation import ConversationCreate


class ConversationService:
    def __init__(
        self,
        conversations: ConversationRepository,
        bots: BotRepository,
        users: UserRepository,
    ) -> None:
        self.conversations = conversations
        self.bots = bots
        self.users = users

    async def create_conversation(
        self,
        payload: ConversationCreate,
    ) -> tuple[Conversation, list[ConversationMember]]:
        user_member_ids = list(dict.fromkeys(payload.user_member_ids))
        created_by_user_id = payload.created_by_user_id
        if created_by_user_id is not None and created_by_user_id not in user_member_ids:
            user_member_ids.append(created_by_user_id)

        bot_member_ids = list(dict.fromkeys(payload.bot_member_ids))
        self._validate_membership_shape(payload.conversation_type, user_member_ids, bot_member_ids)
        for user_id in user_member_ids:
            if await self.users.get(user_id) is None:
                msg = f"User {user_id} does not exist."
                raise ValueError(msg)
        for bot_id in bot_member_ids:
            if await self.bots.get(bot_id) is None:
                msg = f"Bot {bot_id} does not exist."
                raise ValueError(msg)

        conversation = await self.conversations.create(
            conversation_type=payload.conversation_type,
            title=payload.title,
            created_by_user_id=payload.created_by_user_id,
            metadata=payload.metadata,
        )
        members: list[ConversationMember] = []
        for user_id in user_member_ids:
            members.append(await self.conversations.add_user_member(conversation.id, user_id))
        for bot_id in bot_member_ids:
            members.append(await self.conversations.add_bot_member(conversation.id, bot_id))

        await self.conversations.session.commit()
        await self.conversations.session.refresh(conversation)
        return conversation, members

    async def get_conversation(
        self,
        conversation_id: uuid.UUID,
    ) -> tuple[Conversation, list[ConversationMember]] | None:
        conversation = await self.conversations.get(conversation_id)
        if conversation is None:
            return None
        members = await self.conversations.get_members(conversation_id)
        return conversation, members

    async def list_conversations(
        self,
        *,
        user_id: uuid.UUID | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Conversation]:
        return await self.conversations.list(user_id=user_id, limit=limit, offset=offset)

    @staticmethod
    def _validate_membership_shape(
        conversation_type: ConversationType,
        user_member_ids: list[uuid.UUID],
        bot_member_ids: list[uuid.UUID],
    ) -> None:
        if not user_member_ids and not bot_member_ids:
            msg = "A conversation needs at least one member."
            raise ValueError(msg)
        if conversation_type == ConversationType.BOT and not bot_member_ids:
            msg = "A bot conversation needs at least one bot member."
            raise ValueError(msg)
        if conversation_type == ConversationType.HUMAN and bot_member_ids:
            msg = "Human conversations cannot include bot members."
            raise ValueError(msg)
