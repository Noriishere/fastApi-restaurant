from sqlalchemy import Column, Integer, String, Enum, DateTime, func, Text, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base
from enum import Enum as PyEnum


class Categories(Base):
    __tablename__ = "categories"

    id = Column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    name = Column(String(100))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    menu_items = relationship(
        "MenuItem", back_populates="categories", cascade="all, delete-orphan"
    )
