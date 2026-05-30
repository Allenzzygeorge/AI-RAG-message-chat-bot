import uuid

from app.models.bot import BotDefinition
from app.repositories.bots import BotRepository
from app.schemas.bot import BotCreate


class BotService:
    def __init__(self, bots: BotRepository) -> None:
        self.bots = bots

    async def create_bot(self, payload: BotCreate) -> BotDefinition:
        bot = await self.bots.create(payload)
        await self.bots.session.commit()
        await self.bots.session.refresh(bot)
        return bot

    async def get_bot(self, bot_id: uuid.UUID) -> BotDefinition | None:
        return await self.bots.get(bot_id)

    async def list_bots(self, *, limit: int = 50, offset: int = 0) -> list[BotDefinition]:
        return await self.bots.list(limit=limit, offset=offset)
