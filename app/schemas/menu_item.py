from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.schemas.category import CategoryResponse

class MenuItemBase(BaseModel):
    category_id: UUID
    name: str
    description: str | None = None
    price: Decimal
    image_url: str | None = None
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemUpdate(BaseModel):
    category_id: UUID | None = None
    name: str | None = None
    description: str | None = None
    price: Decimal | None = None
    image_url: str | None = None
    is_available: bool | None = None


class MenuItemDetailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
    price: Decimal
    image_url: str | None
    is_available: bool
    created_at: datetime

    category: CategoryResponse

class MenuItemResponse(MenuItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime