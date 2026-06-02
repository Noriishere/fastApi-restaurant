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


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    category_id = Column(
        UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False
    )

    description = Column(Text, nullable=False)
    price = Column(Numeric(12, 2), nullable=False)
    image_url = Column(String(255), nullable=False)
    is_available = Column(Boolean, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
