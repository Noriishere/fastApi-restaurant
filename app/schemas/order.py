# app/schemas/order.py

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.orders import StatusEnum


class OrderBase(BaseModel):
    table_id: UUID
    customer_id: UUID
    created_by: UUID


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    table_id: UUID | None = None
    customer_id: UUID | None = None
    status: StatusEnum | None = None
    total_amount: Decimal | None = None


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    table_id: UUID
    customer_id: UUID
    status: StatusEnum
    total_amount: Decimal
    created_by: UUID
    created_at: datetime
    updated_at: datetime


class OrderDetailResponse(OrderResponse):
    pass