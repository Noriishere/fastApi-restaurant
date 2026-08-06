import uuid

from sqlalchemy import Column, Integer, String, Enum, DateTime, func
from app.database import Base
from enum import Enum as PyEnum


class StatusEnum(str, PyEnum):
    AVAILABLE = "available"
    OCCUPIED = "occupied"
    RESERVED = "reserved"


class Table(Base):
    __tablename__ = "tables"

    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    table_number = Column(Integer, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)
    status = Column(
        Enum(StatusEnum, values_callable=lambda obj: [e.value for e in obj]),
        nullable=False
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
