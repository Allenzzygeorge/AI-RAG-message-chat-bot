from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_bot_service
from app.api.errors import raise_service_error
from app.schemas.bot import BotCreate, BotRead
from app.services.bots import BotService

router = APIRouter()


@router.post("", response_model=BotRead, status_code=status.HTTP_201_CREATED)
async def create_bot(
    payload: BotCreate,
    service: BotService = Depends(get_bot_service),
) -> BotRead:
    try:
        bot = await service.create_bot(payload)
    except Exception as error:
        raise_service_error(error)
    return BotRead.model_validate(bot)


@router.get("", response_model=list[BotRead])
async def list_bots(
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    service: BotService = Depends(get_bot_service),
) -> list[BotRead]:
    bots = await service.list_bots(limit=limit, offset=offset)
    return [BotRead.model_validate(bot) for bot in bots]


@router.get("/{bot_id}", response_model=BotRead)
async def get_bot(
    bot_id: UUID,
    service: BotService = Depends(get_bot_service),
) -> BotRead:
    bot = await service.get_bot(bot_id)
    if bot is None:
        raise_service_error(LookupError("Bot not found."))
    return BotRead.model_validate(bot)
