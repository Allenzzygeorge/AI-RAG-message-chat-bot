from collections.abc import AsyncIterator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.bots import BotRepository
from app.repositories.conversations import ConversationRepository
from app.repositories.files import FileRepository
from app.repositories.messages import MessageRepository
from app.repositories.users import UserRepository
from app.services.bots import BotService
from app.services.conversations import ConversationService
from app.services.files import FileService
from app.services.messages import MessageService
from app.services.retrieval import RetrievalService
from app.services.storage import MinioStorageService, StorageService
from app.services.users import UserService


async def get_storage_service() -> StorageService:
    return MinioStorageService()


async def get_bot_service(
    session: AsyncSession = Depends(get_session),
) -> AsyncIterator[BotService]:
    yield BotService(BotRepository(session))


async def get_user_service(
    session: AsyncSession = Depends(get_session),
) -> AsyncIterator[UserService]:
    yield UserService(UserRepository(session))


async def get_conversation_service(
    session: AsyncSession = Depends(get_session),
) -> AsyncIterator[ConversationService]:
    yield ConversationService(
        ConversationRepository(session),
        BotRepository(session),
        UserRepository(session),
    )


async def get_message_service(
    session: AsyncSession = Depends(get_session),
) -> AsyncIterator[MessageService]:
    yield MessageService(
        MessageRepository(session),
        ConversationRepository(session),
    )


async def get_file_service(
    session: AsyncSession = Depends(get_session),
    storage: StorageService = Depends(get_storage_service),
) -> AsyncIterator[FileService]:
    yield FileService(
        FileRepository(session),
        ConversationRepository(session),
        storage,
    )


async def get_retrieval_service(
    session: AsyncSession = Depends(get_session),
) -> AsyncIterator[RetrievalService]:
    yield RetrievalService(
        FileRepository(session),
        ConversationRepository(session),
    )
