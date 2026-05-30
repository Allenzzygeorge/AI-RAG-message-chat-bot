from pydantic import BaseModel, Field

from app.schemas.common import TimestampedModel


class UserCreate(BaseModel):
    display_name: str = Field(min_length=1, max_length=120)
    handle: str = Field(min_length=1, max_length=80)


class UserRead(TimestampedModel):
    display_name: str
    handle: str
