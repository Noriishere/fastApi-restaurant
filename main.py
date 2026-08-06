from fastapi import FastAPI

from app.api import (
    category_router,
    menu_item_router,
    table_router,
    order_router,
    payment_router,
    auth_router,
    user_router,
    dashboard_router,
)

app = FastAPI(
    title="NorRestaurant API",
    version="1.0.0",
    description="NorRestaurant Management System API (FastAPI + MySQL)",
)


@app.get("/")
def root():
    return {
        "message": "NorRestaurant API Running",
        "docs": "/docs",
        "version": "1.0.0"
    }


app.include_router(auth_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(category_router, prefix="/api/v1")
app.include_router(menu_item_router, prefix="/api/v1")
app.include_router(table_router, prefix="/api/v1")
app.include_router(order_router, prefix="/api/v1")
app.include_router(payment_router, prefix="/api/v1")
app.include_router(dashboard_router, prefix="/api/v1")