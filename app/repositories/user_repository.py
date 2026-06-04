from uuid import UUID

from sqlalchemy.orm import Session

from app.models import User
from app.schemas import (
    UserCreate,
    UserUpdate,
)


class UserRepository:

    def get_all(
        self,
        db: Session,
    ) -> list[User]:
        return db.query(User).all()

    def get_by_id(
        self,
        db: Session,
        user_id: UUID,
    ) -> User | None:
        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_by_email(
        self,
        db: Session,
        email: str,
    ) -> User | None:
        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    def create(
        self,
        db: Session,
        user_data: UserCreate,
    ) -> User:

        user = User(
            **user_data.model_dump()
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    def update(
        self,
        db: Session,
        user: User,
        user_data: UserUpdate,
    ) -> User:

        for key, value in (
            user_data.model_dump(
                exclude_unset=True
            ).items()
        ):
            setattr(user, key, value)

        db.commit()
        db.refresh(user)

        return user

    def delete(
        self,
        db: Session,
        user: User,
    ) -> None:

        db.delete(user)
        db.commit()