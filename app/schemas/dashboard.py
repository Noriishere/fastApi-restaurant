from datetime import date
from decimal import Decimal
from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total_sales: Decimal
    total_orders: int
    pending_orders: int
    completed_orders: int
    cancelled_orders: int
    total_categories: int
    total_menu_items: int
    available_tables: int
    occupied_tables: int
    total_users: int


class DailySalesReport(BaseModel):
    date: str
    total_orders: int
    total_sales: Decimal


class TopSellingMenuItem(BaseModel):
    menu_item_id: str
    menu_item_name: str
    total_quantity_sold: int
    total_revenue: Decimal
