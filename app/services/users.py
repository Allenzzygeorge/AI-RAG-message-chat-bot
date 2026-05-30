import uuid

from app.models.user import User
from app.repositories.users import UserRepository
from app.schemas.user import UserCreate


class UserService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    async def create_user(self, payload: UserCreate) -> User:
        user = await self.users.create(payload)
        await self.users.session.commit()
        await self.users.session.refresh(user)
        return user

    async def get_user(self, user_id: uuid.UUID) -> User | None:
        return await self.users.get(user_id)

    async def list_users(self, *, limit: int = 50, offset: int = 0) -> list[User]:
        return await self.users.list(limit=limit, offset=offset)
