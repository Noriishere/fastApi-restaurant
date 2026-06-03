from uuid import UUID

from sqlalchemy.orm import Session

from app.models import Categories as Category
from app.schemas import CategoryCreate, CategoryUpdate


class CategoryRepository:

    def get_all(self, db: Session) -> list[Category]:
        return db.query(Category).all()

    def get_by_id(self, db: Session, category_id: UUID) -> Category | None:
        return db.query(Category).filter(Category.id == category_id).first()

    def create(self, db: Session, category_data: CategoryCreate) -> Category:
        category = Category(**category_data.model_dump())

        db.add(category)
        db.commit()
        db.refresh(category)

        return category

    def update(
        self, db: Session, category: Category, category_data: CategoryUpdate
    ) -> Category:

        for key, value in category_data.model_dump(exclude_unset=True).items():
            setattr(category, key, value)

        db.commit()
        db.refresh(category)

        return category

    def delete(self, db: Session, category: Category) -> None:
        db.delete(category)
        db.commit()