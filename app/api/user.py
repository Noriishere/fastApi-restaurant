from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.services import UserService
from app.api.dependencies import require_roles
from app.models.users import RoleEnum, User

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)

service = UserService()


@router.get(
    "/",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles([RoleEnum.ADMIN]))],
)
def get_users(
    db: Session = Depends(get_db),
):
    return service.get_users(db)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles([RoleEnum.ADMIN]))],
)
def get_user(
    user_id: UUID,
    db: Session = Depends(get_db),
):
    user = service.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles([RoleEnum.ADMIN]))],
)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
):
    try:
        return service.create_user(db, data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles([RoleEnum.ADMIN]))],
)
def update_user(
    user_id: UUID,
    data: UserUpdate,
    db: Session = Depends(get_db),
):
    user = service.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return service.update_user(db, user, data)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_roles([RoleEnum.ADMIN]))],
)
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db),
):
    user = service.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    service.delete_user(db, user)
    return None
