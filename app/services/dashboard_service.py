from datetime import date, datetime
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import Order, Payment, Table, Categories, MenuItem, User, OrderItem
from app.models.orders import StatusEnum as OrderStatusEnum
from app.models.tables import StatusEnum as TableStatusEnum
from app.models.payments import StatusEnum as PaymentStatusEnum
from app.schemas.dashboard import DashboardSummary, DailySalesReport, TopSellingMenuItem


class DashboardService:

    def get_summary(self, db: Session) -> DashboardSummary:
        # Total sales from completed orders or paid payments
        total_sales_res = db.query(func.coalesce(func.sum(Order.total_amount), 0)).filter(
            Order.status == OrderStatusEnum.COMPLETED
        ).scalar()

        total_orders = db.query(func.count(Order.id)).scalar() or 0
        pending_orders = db.query(func.count(Order.id)).filter(Order.status == OrderStatusEnum.PENDING).scalar() or 0
        completed_orders = db.query(func.count(Order.id)).filter(Order.status == OrderStatusEnum.COMPLETED).scalar() or 0
        cancelled_orders = db.query(func.count(Order.id)).filter(Order.status == OrderStatusEnum.CANCELLED).scalar() or 0

        total_categories = db.query(func.count(Categories.id)).scalar() or 0
        total_menu_items = db.query(func.count(MenuItem.id)).scalar() or 0

        available_tables = db.query(func.count(Table.id)).filter(Table.status == TableStatusEnum.AVAILABLE).scalar() or 0
        occupied_tables = db.query(func.count(Table.id)).filter(Table.status == TableStatusEnum.OCCUPIED).scalar() or 0

        total_users = db.query(func.count(User.id)).scalar() or 0

        return DashboardSummary(
            total_sales=Decimal(str(total_sales_res)),
            total_orders=total_orders,
            pending_orders=pending_orders,
            completed_orders=completed_orders,
            cancelled_orders=cancelled_orders,
            total_categories=total_categories,
            total_menu_items=total_menu_items,
            available_tables=available_tables,
            occupied_tables=occupied_tables,
            total_users=total_users,
        )

    def get_sales_report(
        self, db: Session, start_date: date | None = None, end_date: date | None = None
    ) -> list[DailySalesReport]:
        query = db.query(
            func.date(Order.created_at).label("sales_date"),
            func.count(Order.id).label("total_orders"),
            func.coalesce(func.sum(Order.total_amount), 0).label("total_sales"),
        ).filter(Order.status == OrderStatusEnum.COMPLETED)

        if start_date:
            query = query.filter(func.date(Order.created_at) >= start_date)
        if end_date:
            query = query.filter(func.date(Order.created_at) <= end_date)

        results = query.group_by(func.date(Order.created_at)).order_by(func.date(Order.created_at).desc()).all()

        return [
            DailySalesReport(
                date=str(r.sales_date),
                total_orders=r.total_orders,
                total_sales=Decimal(str(r.total_sales)),
            )
            for r in results
        ]

    def get_top_selling_items(self, db: Session, limit: int = 5) -> list[TopSellingMenuItem]:
        results = db.query(
            MenuItem.id.label("menu_item_id"),
            MenuItem.name.label("menu_item_name"),
            func.coalesce(func.sum(OrderItem.quantity), 0).label("total_quantity_sold"),
            func.coalesce(func.sum(OrderItem.subtotal), 0).label("total_revenue"),
        ).join(OrderItem, MenuItem.id == OrderItem.menu_item_id)\
         .group_by(MenuItem.id, MenuItem.name)\
         .order_by(func.sum(OrderItem.quantity).desc())\
         .limit(limit).all()

        return [
            TopSellingMenuItem(
                menu_item_id=str(r.menu_item_id),
                menu_item_name=r.menu_item_name,
                total_quantity_sold=int(r.total_quantity_sold),
                total_revenue=Decimal(str(r.total_revenue)),
            )
            for r in results
        ]
