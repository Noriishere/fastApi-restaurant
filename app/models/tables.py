from sqlalchemy import Column, Integer, String, Enum, DateTime, func, Text, text
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base
from enum import Enum as PyEnum

class StatusEnum(str, PyEnum):
    AVAILABLE = "available"
    OCCUPIED = "occupied"
    RESERVED = "reserved"
    
class Table(Base):
    __tablename__ = "tables"

    id = Column(
    UUID(as_uuid=True),
    primary_key=True,
    server_default=text("gen_random_uuid()")
    )
    table_number = Column(Integer, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)
    status = Column(
    Enum(
        StatusEnum,
        name="status",
        create_type=False
    ),
    nullable=False
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())