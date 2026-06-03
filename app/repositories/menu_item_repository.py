from uuid import UUID

from sqlalchemy.orm import Session

from app.models import MenuItem
from app.schemas import MenuItemCreate, MenuItemUpdate


class MenuItemRepository:

    def get_all(
        self,
        db: Session,
    ) -> list[MenuItem]:
        return db.query(MenuItem).all()

    def get_by_id(
        self,
        db: Session,
        menu_item_id: UUID,
    ) -> MenuItem | None:
        return db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    def get_by_category(
        self,
        db: Session,
        category_id: UUID,
    ) -> list[MenuItem]:
        return db.query(MenuItem).filter(MenuItem.category_id == category_id).all()

    def create(
        self,
        db: Session,
        menu_item_data: MenuItemCreate,
    ) -> MenuItem:

        menu_item = MenuItem(**menu_item_data.model_dump())

        db.add(menu_item)
        db.commit()
        db.refresh(menu_item)

        return menu_item

    def update(
        self,
        db: Session,
        menu_item: MenuItem,
        menu_item_data: MenuItemUpdate,
    ) -> MenuItem:

        for key, value in menu_item_data.model_dump(exclude_unset=True).items():
            setattr(menu_item, key, value)

        db.commit()
        db.refresh(menu_item)

        return menu_item

    def delete(
        self,
        db: Session,
        menu_item: MenuItem,
    ) -> None:

        db.delete(menu_item)
        db.commit()

    def get_available_items(
        self,
        db: Session,
    ) -> list[MenuItem]:
        return db.query(MenuItem).filter(MenuItem.is_available == True).all()
