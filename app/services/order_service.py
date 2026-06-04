from uuid import UUID

from sqlalchemy.orm import Session

from app.models.orders import StatusEnum
from app.repositories import (
    OrderRepository,
    TableRepository,
    UserRepository,
)
from app.schemas import (
    OrderCreate,
    OrderUpdate,
)


class OrderService:

    def __init__(self):
        self.repository = OrderRepository()
        self.table_repository = TableRepository()
        self.user_repository = UserRepository()

    def get_orders(
        self,
        db: Session,
    ):
        return self.repository.get_all(db)

    def get_order(
        self,
        db: Session,
        order_id: UUID,
    ):
        return self.repository.get_by_id(
            db,
            order_id,
        )

    def get_orders_by_table(
        self,
        db: Session,
        table_id: UUID,
    ):
        return self.repository.get_by_table_id(
            db,
            table_id,
        )

    def get_orders_by_status(
        self,
        db: Session,
        status: StatusEnum,
    ):
        return self.repository.get_by_status(
            db,
            status,
        )

    def create_order(
        self,
        db: Session,
        data: OrderCreate,
    ):
        table = self.table_repository.get_by_id(
            db,
            data.table_id,
        )

        if not table:
            raise ValueError(
                "Table not found"
            )

        customer = self.user_repository.get_by_id(
            db,
            data.customer_id,
        )

        if not customer:
            raise ValueError(
                "Customer not found"
            )

        created_by = self.user_repository.get_by_id(
            db,
            data.created_by,
        )

        if not created_by:
            raise ValueError(
                "Created by user not found"
            )

        return self.repository.create(
            db,
            data,
        )

    def update_order(
        self,
        db: Session,
        order,
        data: OrderUpdate,
    ):
        return self.repository.update(
            db,
            order,
            data,
        )

    def delete_order(
        self,
        db: Session,
        order,
    ):
        return self.repository.delete(
            db,
            order,
        )