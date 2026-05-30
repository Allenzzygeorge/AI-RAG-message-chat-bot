import uuid
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import FileKind, ProcessingStatus
from app.models.file import ConversationFile, FileChunk


class FileRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_file(
        self,
        *,
        file_id: uuid.UUID,
        conversation_id: uuid.UUID,
        uploaded_by_user_id: uuid.UUID | None,
        original_filename: str,
        content_type: str,
        file_kind: FileKind,
        object_key: str,
        size_bytes: int,
        metadata: dict[str, Any] | None = None,
        tags: list[str] | None = None,
    ) -> ConversationFile:
        file = ConversationFile(
            id=file_id,
            conversation_id=conversation_id,
            uploaded_by_user_id=uploaded_by_user_id,
            original_filename=original_filename,
            content_type=content_type,
            file_kind=file_kind,
            object_key=object_key,
            size_bytes=size_bytes,
            processing_status=ProcessingStatus.UPLOADED,
            metadata_=metadata or {},
            tags=tags or [],
        )
        self.session.add(file)
        await self.session.flush()
        return file

    async def get_file(self, file_id: uuid.UUID) -> ConversationFile | None:
        return await self.session.get(ConversationFile, file_id)

    async def list_for_conversation(
        self,
        conversation_id: uuid.UUID,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> list[ConversationFile]:
        result = await self.session.scalars(
            select(ConversationFile)
            .where(ConversationFile.conversation_id == conversation_id)
            .order_by(ConversationFile.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(result)

    async def count_ready_files(self, conversation_id: uuid.UUID) -> int:
        result = await self.session.scalars(
            select(ConversationFile.id).where(
                ConversationFile.conversation_id == conversation_id,
                ConversationFile.processing_status == ProcessingStatus.READY,
            )
        )
        return len(list(result))

    async def create_chunk(
        self,
        *,
        conversation_id: uuid.UUID,
        file_id: uuid.UUID,
        chunk_index: int,
        text: str,
        embedding: list[float] | None,
        metadata: dict[str, Any] | None = None,
    ) -> FileChunk:
        chunk = FileChunk(
            conversation_id=conversation_id,
            file_id=file_id,
            chunk_index=chunk_index,
            text=text,
            embedding=embedding,
            metadata_=metadata or {},
        )
        self.session.add(chunk)
        await self.session.flush()
        return chunk
