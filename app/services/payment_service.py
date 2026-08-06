from uuid import UUID
from sqlalchemy.orm import Session

from app.repositories import PaymentRepository, OrderRepository
from app.schemas import PaymentCreate, PaymentUpdate
from app.models.orders import StatusEnum as OrderStatusEnum


class PaymentService:

    def __init__(self):
        self.repository = PaymentRepository()
        self.order_repository = OrderRepository()

    def get_payments(self, db: Session):
        return self.repository.get_all(db)

    def get_payment(self, db: Session, payment_id: UUID):
        return self.repository.get_by_id(db, payment_id)

    def get_payment_by_order(self, db: Session, order_id: UUID):
        return self.repository.get_by_order_id(db, order_id)

    def create_payment(self, db: Session, data: PaymentCreate):
        order = self.order_repository.get_by_id(db, data.order_id)
        if not order:
            raise ValueError("Order not found")

        if order.status == OrderStatusEnum.CANCELLED:
            raise ValueError("Cannot pay for a cancelled order")

        if order.status == OrderStatusEnum.COMPLETED:
            raise ValueError("Order has already been completed and paid")

        existing_payment = self.repository.get_by_order_id(db, data.order_id)
        if existing_payment:
            raise ValueError("Payment for this order already exists")

        # Create payment with amount from order
        payment = self.repository.create(db, data, amount=order.total_amount)

        # Update order status to COMPLETED
        self.order_repository.update(
            db, order, OrderUpdate(status=OrderStatusEnum.COMPLETED)
        )

        return payment

    def update_payment(self, db: Session, payment, data: PaymentUpdate):
        return self.repository.update(db, payment, data)

    def delete_payment(self, db: Session, payment):
        return self.repository.delete(db, payment)
