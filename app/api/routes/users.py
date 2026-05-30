from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_user_service
from app.api.errors import raise_service_error
from app.schemas.user import UserCreate, UserRead
from app.services.users import UserService

router = APIRouter()


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: UserCreate,
    service: UserService = Depends(get_user_service),
) -> UserRead:
    try:
        user = await service.create_user(payload)
    except Exception as error:
        raise_service_error(error)
    return UserRead.model_validate(user)


@router.get("", response_model=list[UserRead])
async def list_users(
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    service: UserService = Depends(get_user_service),
) -> list[UserRead]:
    users = await service.list_users(limit=limit, offset=offset)
    return [UserRead.model_validate(user) for user in users]


@router.get("/{user_id}", response_model=UserRead)
async def get_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
) -> UserRead:
    user = await service.get_user(user_id)
    if user is None:
        raise_service_error(LookupError("User not found."))
    return UserRead.model_validate(user)
