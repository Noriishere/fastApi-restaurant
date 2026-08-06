from sqlalchemy.orm import Session

from app.repositories import UserRepository
from app.schemas.user import UserCreate, UserLogin, Token, UserResponse
from app.utils.security import verify_password, create_access_token


class AuthService:

    def __init__(self):
        self.user_repository = UserRepository()

    def register(self, db: Session, data: UserCreate):
        existing_user = self.user_repository.get_by_email(db, data.email)
        if existing_user:
            raise ValueError("Email already registered")

        user = self.user_repository.create(db, data)
        return user

    def login(self, db: Session, data: UserLogin) -> Token:
        user = self.user_repository.get_by_email(db, data.email)
        if not user or not verify_password(data.password, user.password):
            raise ValueError("Invalid email or password")

        access_token = create_access_token(
            data={"sub": str(user.id), "role": user.role}
        )

        return Token(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse.model_validate(user)
        )
