from uuid import UUID

from sqlalchemy.orm import Session

from app.repositories import TableRepository
from app.schemas import (
    TableCreate,
    TableUpdate,
)


class TableService:

    def __init__(self):
        self.repository = TableRepository()

    def get_tables(
        self,
        db: Session,
    ):
        return self.repository.get_all(db)

    def get_available_tables(
        self,
        db: Session,
    ):
        return self.repository.get_available_tables(db)

    def get_table(
        self,
        db: Session,
        table_id: UUID,
    ):
        return self.repository.get_by_id(
            db,
            table_id,
        )

    def create_table(
        self,
        db: Session,
        data: TableCreate,
    ):
        return self.repository.create(
            db,
            data,
        )

    def update_table(
        self,
        db: Session,
        table,
        data: TableUpdate,
    ):
        return self.repository.update(
            db,
            table,
            data,
        )

    def delete_table(
        self,
        db: Session,
        table,
    ):
        return self.repository.delete(
            db,
            table,
        )