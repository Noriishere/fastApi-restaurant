from fastapi import FastAPI

from app.api import (
    category_router,
    menu_item_router,
    table_router,
    order_router,
)

app = FastAPI(
    title="Restaurant API",
    version="1.0.0",
    description="Restaurant Management System API",
)


@app.get("/")
def root():
    return {
        "message": "Restaurant API Running"
    }


app.include_router(category_router, prefix="/api/v1")
app.include_router(menu_item_router, prefix="/api/v1")
app.include_router(table_router, prefix="/api/v1")
app.include_router(order_router, prefix="/api/v1")