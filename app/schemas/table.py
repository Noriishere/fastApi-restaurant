# app/schemas/table.py

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.tables import StatusEnum


class TableBase(BaseModel):
    table_number: int
    capacity: int


class TableCreate(TableBase):
    status: StatusEnum = StatusEnum.AVAILABLE


class TableUpdate(BaseModel):
    table_number: int | None = None
    capacity: int | None = None
    status: StatusEnum | None = None


class TableResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    table_number: int
    capacity: int
    status: StatusEnum
    created_at: datetime