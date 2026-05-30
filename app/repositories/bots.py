import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.bot import BotDefinition
from app.schemas.bot import BotCreate


class BotRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, payload: BotCreate) -> BotDefinition:
        bot = BotDefinition(**payload.model_dump())
        self.session.add(bot)
        await self.session.flush()
        return bot

    async def get(self, bot_id: uuid.UUID) -> BotDefinition | None:
        return await self.session.get(BotDefinition, bot_id)

    async def list(self, limit: int = 50, offset: int = 0) -> list[BotDefinition]:
        result = await self.session.scalars(
            select(BotDefinition)
            .order_by(BotDefinition.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(result)
