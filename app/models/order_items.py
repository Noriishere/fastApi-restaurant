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
)
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base
from enum import Enum as PyEnum


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=False)
    menu_item_id = Column(
        UUID(as_uuid=True), ForeignKey("menu_items.id"), nullable=False
    )
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(12, 2), nullable=False)
    subtotal = Column(Numeric(12, 2), nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
