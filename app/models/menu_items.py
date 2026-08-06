import uuid

from sqlalchemy import (
    Column,
    String,
    DateTime,
    func,
    Text,
    ForeignKey,
    Boolean,
    Numeric,
)
from sqlalchemy.orm import relationship
from app.database import Base


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )

    category_id = Column(
        String(36), ForeignKey("categories.id"), nullable=False
    )
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    price = Column(Numeric(12, 2), nullable=False)
    image_url = Column(String(255), nullable=False)
    is_available = Column(Boolean, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    categories = relationship("Categories", back_populates="menu_items")

    order_items = relationship("OrderItem", back_populates="menu_item")
