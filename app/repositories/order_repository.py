from uuid import UUID

from sqlalchemy.orm import Session

from app.models import Order
from app.schemas import (
    OrderCreate,
    OrderUpdate,
)
from app.models.orders import StatusEnum


class OrderRepository:

    def get_all(
        self,
        db: Session,
    ) -> list[Order]:
        return db.query(Order).all()

    def get_by_id(
        self,
        db: Session,
        order_id: UUID,
    ) -> Order | None:
        return (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

    def get_by_table_id(
        self,
        db: Session,
        table_id: UUID,
    ) -> list[Order]:
        return (
            db.query(Order)
            .filter(Order.table_id == table_id)
            .all()
        )

    def get_by_status(
        self,
        db: Session,
        status: StatusEnum,
    ) -> list[Order]:
        return (
            db.query(Order)
            .filter(Order.status == status)
            .all()
        )

    def create(
        self,
        db: Session,
        order_data: OrderCreate,
    ) -> Order:

        order = Order(
            **order_data.model_dump()
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        return order

    def update(
        self,
        db: Session,
        order: Order,
        order_data: OrderUpdate,
    ) -> Order:

        for key, value in (
            order_data.model_dump(
                exclude_unset=True
            ).items()
        ):
            setattr(order, key, value)

        db.commit()
        db.refresh(order)

        return order

    def delete(
        self,
        db: Session,
        order: Order,
    ) -> None:

        db.delete(order)
        db.commit()