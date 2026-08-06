from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session

from app.models import Payment
from app.schemas import PaymentCreate, PaymentUpdate
from app.models.payments import StatusEnum


class PaymentRepository:

    def get_all(self, db: Session) -> list[Payment]:
        return db.query(Payment).all()

    def get_by_id(self, db: Session, payment_id: UUID) -> Payment | None:
        return db.query(Payment).filter(Payment.id == str(payment_id)).first()

    def get_by_order_id(self, db: Session, order_id: UUID) -> Payment | None:
        return db.query(Payment).filter(Payment.order_id == str(order_id)).first()

    def create(self, db: Session, payment_data: PaymentCreate, amount: float) -> Payment:
        payment = Payment(
            order_id=str(payment_data.order_id),
            method=payment_data.method,
            amount=amount,
            status=StatusEnum.PAID,
            paid_at=datetime.now()
        )
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    def update(self, db: Session, payment: Payment, payment_data: PaymentUpdate) -> Payment:
        for key, value in payment_data.model_dump(exclude_unset=True).items():
            if key == "order_id" and value:
                value = str(value)
            setattr(payment, key, value)

        db.commit()
        db.refresh(payment)
        return payment

    def delete(self, db: Session, payment: Payment) -> None:
        db.delete(payment)
        db.commit()
