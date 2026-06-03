from sqlalchemy import (
    Column,
    Integer,
    String,
    Enum,
    DateTime,
    func,
    Text,
    text,
    ForeignKey,
    Numeric,
)
from sqlalchemy.dialects.postgresql import UUID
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
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    table_id = Column(UUID(as_uuid=True), ForeignKey("tables.id"), nullable=False)
    customer_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    status = Column(
        Enum(StatusEnum, name="status", create_type=False),
        nullable=False,
        default=StatusEnum.PENDING,
    )
    total_amount = Column(Numeric(12, 2), nullable=False, default=0)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    order_items = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan"
    )

    payment = relationship("Payment", back_populates="order", uselist=False)