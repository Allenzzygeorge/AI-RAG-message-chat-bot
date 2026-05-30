import uuid

from fastapi import UploadFile

from app.core.config import get_settings
from app.models.file import ConversationFile
from app.repositories.conversations import ConversationRepository
from app.repositories.files import FileRepository
from app.services.file_classifier import classify_file_kind, sanitize_filename
from app.services.storage import StorageService


class FileService:
    def __init__(
        self,
        files: FileRepository,
        conversations: ConversationRepository,
        storage: StorageService,
    ) -> None:
        self.files = files
        self.conversations = conversations
        self.storage = storage
        self.settings = get_settings()

    async def upload_file(
        self,
        conversation_id: uuid.UUID,
        upload: UploadFile,
        *,
        uploaded_by_user_id: uuid.UUID | None,
    ) -> ConversationFile:
        conversation = await self.conversations.get(conversation_id)
        if conversation is None:
            msg = "Conversation not found."
            raise LookupError(msg)
        if uploaded_by_user_id is not None:
            is_member = await self.conversations.member_exists(
                conversation_id=conversation_id,
                user_id=uploaded_by_user_id,
            )
            if not is_member:
                msg = "Uploader is not a member of this conversation."
                raise PermissionError(msg)

        data = await upload.read()
        max_bytes = self.settings.max_upload_mb * 1024 * 1024
        if len(data) > max_bytes:
            msg = f"Upload exceeds {self.settings.max_upload_mb} MB."
            raise ValueError(msg)

        file_id = uuid.uuid4()
        filename = upload.filename or "upload"
        safe_filename = sanitize_filename(filename)
        content_type = upload.content_type or "application/octet-stream"
        file_kind = classify_file_kind(filename, content_type)
        object_key = f"{conversation_id}/{file_id}/{safe_filename}"

        await self.storage.upload_bytes(
            object_key=object_key,
            data=data,
            content_type=content_type,
        )

        file = await self.files.create_file(
            file_id=file_id,
            conversation_id=conversation_id,
            uploaded_by_user_id=uploaded_by_user_id,
            original_filename=filename,
            content_type=content_type,
            file_kind=file_kind,
            object_key=object_key,
            size_bytes=len(data),
        )
        await self.files.session.commit()
        await self.files.session.refresh(file)
        return file

    async def list_files(
        self,
        conversation_id: uuid.UUID,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> list[ConversationFile]:
        if await self.conversations.get(conversation_id) is None:
            msg = "Conversation not found."
            raise LookupError(msg)
        return await self.files.list_for_conversation(
            conversation_id,
            limit=limit,
            offset=offset,
        )
