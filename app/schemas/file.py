from typing import Any
from uuid import UUID

from app.models.enums import FileKind, ProcessingStatus
from app.schemas.common import TimestampedModel, metadata_field


class FileRead(TimestampedModel):
    conversation_id: UUID
    uploaded_by_user_id: UUID | None
    original_filename: str
    content_type: str
    file_kind: FileKind
    object_key: str
    size_bytes: int
    processing_status: ProcessingStatus
    extracted_text: str | None
    metadata: dict[str, Any] = metadata_field()
    tags: list[str]
