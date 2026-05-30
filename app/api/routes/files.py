from uuid import UUID

from fastapi import APIRouter, Depends, File, Form, Query, UploadFile, status

from app.api.dependencies import get_file_service
from app.api.errors import raise_service_error
from app.schemas.file import FileRead
from app.services.files import FileService

router = APIRouter()


@router.post(
    "/{conversation_id}/files",
    response_model=FileRead,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def upload_file(
    conversation_id: UUID,
    file: UploadFile = File(...),
    uploaded_by_user_id: UUID | None = Form(default=None),
    service: FileService = Depends(get_file_service),
) -> FileRead:
    try:
        stored_file = await service.upload_file(
            conversation_id,
            file,
            uploaded_by_user_id=uploaded_by_user_id,
        )
    except Exception as error:
        raise_service_error(error)
    return FileRead.model_validate(stored_file)


@router.get(
    "/{conversation_id}/files",
    response_model=list[FileRead],
    response_model_by_alias=False,
)
async def list_files(
    conversation_id: UUID,
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    service: FileService = Depends(get_file_service),
) -> list[FileRead]:
    try:
        files = await service.list_files(conversation_id, limit=limit, offset=offset)
    except Exception as error:
        raise_service_error(error)
    return [FileRead.model_validate(file) for file in files]
