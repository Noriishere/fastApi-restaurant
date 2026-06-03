from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

class CategoryBase(BaseModel):
    name: str
    
class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name : str | None = None
    
class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    created_at: datetime