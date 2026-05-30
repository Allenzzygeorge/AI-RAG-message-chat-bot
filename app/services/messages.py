import uuid

from app.models.enums import MessageSenderRole
from app.models.message import Message
from app.repositories.conversations import ConversationRepository
from app.repositories.messages import MessageRepository
from app.schemas.message import MessageCreate, SystemMessageCreate


class MessageService:
    def __init__(
        self,
        messages: MessageRepository,
        conversations: ConversationRepository,
    ) -> None:
        self.messages = messages
        self.conversations = conversations

    async def create_message(
        self,
        conversation_id: uuid.UUID,
        payload: MessageCreate,
    ) -> Message:
        conversation = await self.conversations.get(conversation_id)
        if conversation is None:
            msg = "Conversation not found."
            raise LookupError(msg)

        sender_role = MessageSenderRole.USER
        if payload.sender_bot_id is not None:
            sender_role = MessageSenderRole.BOT

        is_member = await self.conversations.member_exists(
            conversation_id=conversation_id,
            user_id=payload.sender_user_id,
            bot_id=payload.sender_bot_id,
        )
        if not is_member:
            msg = "Sender is not a member of this conversation."
            raise PermissionError(msg)

        message = await self.messages.create(
            conversation_id=conversation_id,
            sender_role=sender_role,
            sender_user_id=payload.sender_user_id,
            sender_bot_id=payload.sender_bot_id,
            body=payload.body,
            reply_to_message_id=payload.reply_to_message_id,
            metadata=payload.metadata,
        )
        await self.messages.session.commit()
        await self.messages.session.refresh(message)
        return message

    async def create_system_message(
        self,
        conversation_id: uuid.UUID,
        payload: SystemMessageCreate,
    ) -> Message:
        conversation = await self.conversations.get(conversation_id)
        if conversation is None:
            msg = "Conversation not found."
            raise LookupError(msg)

        message = await self.messages.create(
            conversation_id=conversation_id,
            sender_role=MessageSenderRole.SYSTEM,
            body=payload.body,
            metadata=payload.metadata,
        )
        await self.messages.session.commit()
        await self.messages.session.refresh(message)
        return message

    async def list_messages(
        self,
        conversation_id: uuid.UUID,
        *,
        limit: int = 50,
        before_message_id: uuid.UUID | None = None,
    ) -> list[Message]:
        if await self.conversations.get(conversation_id) is None:
            msg = "Conversation not found."
            raise LookupError(msg)
        return await self.messages.list_for_conversation(
            conversation_id,
            limit=limit,
            before_message_id=before_message_id,
        )
