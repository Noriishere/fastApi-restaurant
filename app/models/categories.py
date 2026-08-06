import uuid

from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base


class Categories(Base):
    __tablename__ = "categories"

    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name = Column(String(100))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    menu_items = relationship(
        "MenuItem", back_populates="categories", cascade="all, delete-orphan"
    )
