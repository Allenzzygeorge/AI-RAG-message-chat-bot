from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_conversation_service
from app.api.errors import raise_service_error
from app.models.conversation import Conversation, ConversationMember
from app.schemas.conversation import (
    ConversationCreate,
    ConversationMemberRead,
    ConversationRead,
    ConversationWithMembers,
)
from app.services.conversations import ConversationService

router = APIRouter()


def _with_members(
    conversation: Conversation,
    members: list[ConversationMember],
) -> ConversationWithMembers:
    return ConversationWithMembers(
        **ConversationRead.model_validate(conversation).model_dump(),
        members=[ConversationMemberRead.model_validate(member) for member in members],
    )


@router.post(
    "",
    response_model=ConversationWithMembers,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def create_conversation(
    payload: ConversationCreate,
    service: ConversationService = Depends(get_conversation_service),
) -> ConversationWithMembers:
    try:
        conversation, members = await service.create_conversation(payload)
    except Exception as error:
        raise_service_error(error)
    return _with_members(conversation, members)


@router.get("", response_model=list[ConversationRead], response_model_by_alias=False)
async def list_conversations(
    user_id: UUID | None = None,
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    service: ConversationService = Depends(get_conversation_service),
) -> list[ConversationRead]:
    conversations = await service.list_conversations(user_id=user_id, limit=limit, offset=offset)
    return [ConversationRead.model_validate(conversation) for conversation in conversations]


@router.get(
    "/{conversation_id}",
    response_model=ConversationWithMembers,
    response_model_by_alias=False,
)
async def get_conversation(
    conversation_id: UUID,
    service: ConversationService = Depends(get_conversation_service),
) -> ConversationWithMembers:
    result = await service.get_conversation(conversation_id)
    if result is None:
        raise_service_error(LookupError("Conversation not found."))
    conversation, members = result
    return _with_members(conversation, members)
