from sqlalchemy import Column, Integer, String, Enum, DateTime, func, Text, text
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base
from enum import Enum as PyEnum


class RoleEnum(str, PyEnum):
    CUSTOMER = "customer"
    CASHIER = "cashier"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    name = Column(String(100))
    email = Column(String(255), unique=True)
    password = Column(Text, nullable=False)
    role = Column(
        Enum(
            RoleEnum,
            name="role",
            create_type=False,
        ),
        nullable=False,
        default=RoleEnum.CUSTOMER,
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
