from uuid import UUID

from sqlalchemy.orm import Session

from app.repositories.category_repository import (
    CategoryRepository
)
from app.schemas import (
    CategoryCreate,
    CategoryUpdate
)


class CategoryService:

    def __init__(self):
        self.repository = CategoryRepository()

    def get_categories(
        self,
        db: Session
    ):
        return self.repository.get_all(db)

    def get_category(
        self,
        db: Session,
        category_id: UUID
    ):
        return self.repository.get_by_id(
            db,
            category_id
        )

    def create_category(
        self,
        db: Session,
        data: CategoryCreate
    ):
        return self.repository.create(
            db,
            data
        )

    def update_category(
        self,
        db: Session,
        category,
        data: CategoryUpdate
    ):
        return self.repository.update(
            db,
            category,
            data
        )

    def delete_category(
        self,
        db: Session,
        category
    ):
        return self.repository.delete(
            db,
            category
        )