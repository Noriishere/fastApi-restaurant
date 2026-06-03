from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    func,
    Text,
    text,
    ForeignKey,
    Boolean,
    Numeric,
    Enum
)
from sqlalchemy.dialects.postgresql import UUID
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
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=False, unique=True)
    method = Column(Enum(MethodEnum, name="method", create_type=False), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False, default=0)
    status = Column(Enum(StatusEnum, name="statusPayments", create_type=False), nullable=False, default=StatusEnum.PENDING)
    paid_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    order = relationship(
        "Order",
        back_populates="payment"
    )