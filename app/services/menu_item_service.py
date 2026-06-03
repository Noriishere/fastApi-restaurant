from uuid import UUID

from sqlalchemy.orm import Session

from app.repositories import (
    MenuItemRepository,
    CategoryRepository,
)
from app.schemas import (
    MenuItemCreate,
    MenuItemUpdate,
)


class MenuItemService:

    def __init__(self):
        self.repository = MenuItemRepository()
        self.category_repository = CategoryRepository()

    def get_menu_items(
        self,
        db: Session,
    ):
        return self.repository.get_all(db)

    def get_available_menu_items(
        self,
        db: Session,
    ):
        return self.repository.get_available_items(db)

    def get_menu_item(
        self,
        db: Session,
        menu_item_id: UUID,
    ):
        return self.repository.get_by_id(
            db,
            menu_item_id,
        )

    def get_menu_items_by_category(
        self,
        db: Session,
        category_id: UUID,
    ):
        return self.repository.get_by_category(
            db,
            category_id,
        )

    def create_menu_item(
        self,
        db: Session,
        data: MenuItemCreate,
    ):
        category = self.category_repository.get_by_id(
            db,
            data.category_id,
        )

        if not category:
            raise ValueError("Category not found")

        return self.repository.create(
            db,
            data,
        )

    def update_menu_item(
        self,
        db: Session,
        menu_item,
        data: MenuItemUpdate,
    ):
        if data.category_id and not self.category_repository.get_by_id(
            db,
            data.category_id,
        ):
            raise ValueError("Category not found")

        return self.repository.update(
            db,
            menu_item,
            data,
        )

    def delete_menu_item(
        self,
        db: Session,
        menu_item,
    ):
        return self.repository.delete(
            db,
            menu_item,
        )
