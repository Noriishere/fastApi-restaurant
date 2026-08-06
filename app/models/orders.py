import uuid

from sqlalchemy import (
    Column,
    String,
    Enum,
    DateTime,
    func,
    ForeignKey,
    Numeric,
)
from sqlalchemy.orm import relationship
from app.database import Base
from enum import Enum as PyEnum


class StatusEnum(str, PyEnum):
    PENDING = "pending"
    PREPARING = "preparing"
    SERVED = "served"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Order(Base):
    __tablename__ = "orders"

    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    table_id = Column(String(36), ForeignKey("tables.id"), nullable=False)
    customer_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    status = Column(
        Enum(StatusEnum, values_callable=lambda obj: [e.value for e in obj]),
        nullable=False,
        default=StatusEnum.PENDING,
    )
    total_amount = Column(Numeric(12, 2), nullable=False, default=0)
    created_by = Column(String(36), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    order_items = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan"
    )

    payment = relationship("Payment", back_populates="order", uselist=False)