from uuid import UUID
from sqlalchemy.orm import Session

from app.repositories import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def get_users(self, db: Session):
        return self.repository.get_all(db)

    def get_user(self, db: Session, user_id: UUID):
        return self.repository.get_by_id(db, user_id)

    def create_user(self, db: Session, data: UserCreate):
        if self.repository.get_by_email(db, data.email):
            raise ValueError("Email already registered")
        return self.repository.create(db, data)

    def update_user(self, db: Session, user, data: UserUpdate):
        return self.repository.update(db, user, data)

    def delete_user(self, db: Session, user):
        return self.repository.delete(db, user)
