from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class TimestampedModel(ORMModel):
    id: UUID
    created_at: datetime
    updated_at: datetime


JsonDict = dict[str, Any]


def metadata_field() -> Any:
    return Field(default_factory=dict, validation_alias="metadata_")
