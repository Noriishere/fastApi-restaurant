from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.payments import MethodEnum, StatusEnum


class PaymentBase(BaseModel):
    order_id: UUID
    method: MethodEnum


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(BaseModel):
    method: MethodEnum | None = None
    status: StatusEnum | None = None
    paid_at: datetime | None = None


class PaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    order_id: UUID
    method: MethodEnum
    amount: Decimal
    status: StatusEnum
    paid_at: datetime | None
    created_at: datetime