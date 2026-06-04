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
    TableCreate,
    TableUpdate,
    TableResponse,
)
from app.services import TableService

router = APIRouter(
    prefix="/tables",
    tags=["Tables"],
)

service = TableService()


@router.get(
    "/",
    response_model=list[TableResponse],
)
def get_tables(
    db: Session = Depends(get_db),
):
    return service.get_tables(db)


@router.get(
    "/available",
    response_model=list[TableResponse],
)
def get_available_tables(
    db: Session = Depends(get_db),
):
    return service.get_available_tables(db)


@router.get(
    "/{table_id}",
    response_model=TableResponse,
)
def get_table(
    table_id: UUID,
    db: Session = Depends(get_db),
):
    table = service.get_table(
        db,
        table_id,
    )

    if not table:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found",
        )

    return table


@router.post(
    "/",
    response_model=TableResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_table(
    data: TableCreate,
    db: Session = Depends(get_db),
):
    try:
        return service.create_table(
            db,
            data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.put(
    "/{table_id}",
    response_model=TableResponse,
)
def update_table(
    table_id: UUID,
    data: TableUpdate,
    db: Session = Depends(get_db),
):
    table = service.get_table(
        db,
        table_id,
    )

    if not table:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found",
        )

    return service.update_table(
        db,
        table,
        data,
    )


@router.delete(
    "/{table_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_table(
    table_id: UUID,
    db: Session = Depends(get_db),
):
    table = service.get_table(
        db,
        table_id,
    )

    if not table:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found",
        )

    service.delete_table(
        db,
        table,
    )

    return None