from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_message_service
from app.api.errors import raise_service_error
from app.schemas.message import MessageCreate, MessageRead, SystemMessageCreate
from app.services.messages import MessageService

router = APIRouter()


@router.post(
    "/{conversation_id}/messages",
    response_model=MessageRead,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def create_message(
    conversation_id: UUID,
    payload: MessageCreate,
    service: MessageService = Depends(get_message_service),
) -> MessageRead:
    try:
        message = await service.create_message(conversation_id, payload)
    except Exception as error:
        raise_service_error(error)
    return MessageRead.model_validate(message)


@router.post(
    "/{conversation_id}/messages/system",
    response_model=MessageRead,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def create_system_message(
    conversation_id: UUID,
    payload: SystemMessageCreate,
    service: MessageService = Depends(get_message_service),
) -> MessageRead:
    try:
        message = await service.create_system_message(conversation_id, payload)
    except Exception as error:
        raise_service_error(error)
    return MessageRead.model_validate(message)


@router.get(
    "/{conversation_id}/messages",
    response_model=list[MessageRead],
    response_model_by_alias=False,
)
async def list_messages(
    conversation_id: UUID,
    limit: int = Query(default=50, ge=1, le=100),
    before_message_id: UUID | None = None,
    service: MessageService = Depends(get_message_service),
) -> list[MessageRead]:
    try:
        messages = await service.list_messages(
            conversation_id,
            limit=limit,
            before_message_id=before_message_id,
        )
    except Exception as error:
        raise_service_error(error)
    return [MessageRead.model_validate(message) for message in messages]
