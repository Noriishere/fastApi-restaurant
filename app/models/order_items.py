import uuid

from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    func,
    Text,
    ForeignKey,
    Numeric,
    String,
)
from sqlalchemy.orm import relationship

from app.database import Base


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
    )

    order_id = Column(
        String(36),
        ForeignKey("orders.id"),
        nullable=False,
    )

    menu_item_id = Column(
        String(36),
        ForeignKey("menu_items.id"),
        nullable=False,
    )

    quantity = Column(
        Integer,
        nullable=False,
    )

    unit_price = Column(
        Numeric(12, 2),
        nullable=False,
    )

    subtotal = Column(
        Numeric(12, 2),
        nullable=False,
    )

    notes = Column(
        Text,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    # Relationships
    order = relationship(
        "Order",
        back_populates="order_items",
    )

    menu_item = relationship(
        "MenuItem",
        back_populates="order_items",
    )
