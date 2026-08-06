import uuid

from sqlalchemy import Column, String, Enum, DateTime, func, Text
from app.database import Base
from enum import Enum as PyEnum


class RoleEnum(str, PyEnum):
    CUSTOMER = "customer"
    CASHIER = "cashier"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name = Column(String(100))
    email = Column(String(255), unique=True)
    password = Column(Text, nullable=False)
    role = Column(
        Enum(RoleEnum, values_callable=lambda obj: [e.value for e in obj]),
        nullable=False,
        default=RoleEnum.CUSTOMER,
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
