import uuid

from sqlalchemy import (
    Column,
    String,
    DateTime,
    func,
    ForeignKey,
    Numeric,
    Enum,
)
from sqlalchemy.orm import relationship
from app.database import Base
from enum import Enum as PyEnum

class StatusEnum(str, PyEnum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"
    REFUNDED = "refunded"

class MethodEnum(str, PyEnum):
    CASH = "cash"
    QRIS = "qris"
    DEBIT = "debit"
    CREDIT_CARD = "credit_card"

class Payment(Base):
    __tablename__ = "payments"
    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False, unique=True)
    method = Column(
        Enum(MethodEnum, values_callable=lambda obj: [e.value for e in obj]),
        nullable=False
    )
    amount = Column(Numeric(12, 2), nullable=False, default=0)
    status = Column(
        Enum(StatusEnum, values_callable=lambda obj: [e.value for e in obj]),
        nullable=False,
        default=StatusEnum.PENDING
    )
    paid_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    order = relationship(
        "Order",
        back_populates="payment"
    )