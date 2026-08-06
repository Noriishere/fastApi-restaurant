from .category import router as category_router
from .menu_item import router as menu_item_router
from .table import router as table_router
from .order import router as order_router
from .payment import router as payment_router
from .auth import router as auth_router
from .user import router as user_router
from .dashboard import router as dashboard_router

__all__ = [
    "category_router",
    "menu_item_router",
    "table_router",
    "order_router",
    "payment_router",
    "auth_router",
    "user_router",
    "dashboard_router",
]