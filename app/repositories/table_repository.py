from uuid import UUID

from sqlalchemy.orm import Session

from app.models import Table
from app.schemas import TableCreate, TableUpdate
from app.models.tables import StatusEnum


class TableRepository:

    def get_all(
        self,
        db: Session,
    ) -> list[Table]:
        return db.query(Table).all()

    def get_by_id(
        self,
        db: Session,
        table_id: UUID,
    ) -> Table | None:
        return (
            db.query(Table)
            .filter(Table.id == table_id)
            .first()
        )

    def get_available_tables(
        self,
        db: Session,
    ) -> list[Table]:
        return (
            db.query(Table)
            .filter(
                Table.status == StatusEnum.AVAILABLE
            )
            .all()
        )

    def create(
        self,
        db: Session,
        table_data: TableCreate,
    ) -> Table:

        table = Table(
            **table_data.model_dump()
        )

        db.add(table)
        db.commit()
        db.refresh(table)

        return table

    def update(
        self,
        db: Session,
        table: Table,
        table_data: TableUpdate,
    ) -> Table:

        for key, value in (
            table_data.model_dump(
                exclude_unset=True
            ).items()
        ):
            setattr(table, key, value)

        db.commit()
        db.refresh(table)

        return table

    def delete(
        self,
        db: Session,
        table: Table,
    ) -> None:

        db.delete(table)
        db.commit()