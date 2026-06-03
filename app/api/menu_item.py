from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    MenuItemCreate,
    MenuItemUpdate,
    MenuItemResponse,
)
from app.services import MenuItemService

router = APIRouter(
    prefix="/menu-items",
    tags=["Menu Items"],
)

service = MenuItemService()


@router.get(
    "/",
    response_model=list[MenuItemResponse],
)
def get_menu_items(
    db: Session = Depends(get_db),
):
    return service.get_menu_items(db)


@router.get(
    "/available",
    response_model=list[MenuItemResponse],
)
def get_available_menu_items(
    db: Session = Depends(get_db),
):
    return service.get_available_menu_items(db)


@router.get(
    "/category/{category_id}",
    response_model=list[MenuItemResponse],
)
def get_menu_items_by_category(
    category_id: UUID,
    db: Session = Depends(get_db),
):
    return service.get_menu_items_by_category(
        db,
        category_id,
    )


@router.get(
    "/{menu_item_id}",
    response_model=MenuItemResponse,
)
def get_menu_item(
    menu_item_id: UUID,
    db: Session = Depends(get_db),
):
    menu_item = service.get_menu_item(
        db,
        menu_item_id,
    )

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )

    return menu_item


@router.post(
    "/",
    response_model=MenuItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_menu_item(
    data: MenuItemCreate,
    db: Session = Depends(get_db),
):
    try:
        return service.create_menu_item(
            db,
            data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )


@router.put(
    "/{menu_item_id}",
    response_model=MenuItemResponse,
)
def update_menu_item(
    menu_item_id: UUID,
    data: MenuItemUpdate,
    db: Session = Depends(get_db),
):
    menu_item = service.get_menu_item(
        db,
        menu_item_id,
    )

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )

    try:
        return service.update_menu_item(
            db,
            menu_item,
            data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )


@router.delete(
    "/{menu_item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_menu_item(
    menu_item_id: UUID,
    db: Session = Depends(get_db),
):
    menu_item = service.get_menu_item(
        db,
        menu_item_id,
    )

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )

    service.delete_menu_item(
        db,
        menu_item,
    )

    return None
