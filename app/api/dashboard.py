from datetime import date
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.dashboard import DashboardSummary, DailySalesReport, TopSellingMenuItem
from app.services import DashboardService
from app.api.dependencies import require_roles
from app.models.users import RoleEnum

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard & Reports"],
)

service = DashboardService()


@router.get(
    "/summary",
    response_model=DashboardSummary,
    dependencies=[Depends(require_roles([RoleEnum.ADMIN, RoleEnum.CASHIER]))],
)
def get_dashboard_summary(
    db: Session = Depends(get_db),
):
    return service.get_summary(db)


@router.get(
    "/sales-report",
    response_model=list[DailySalesReport],
    dependencies=[Depends(require_roles([RoleEnum.ADMIN, RoleEnum.CASHIER]))],
)
def get_sales_report(
    start_date: date | None = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: date | None = Query(None, description="End date (YYYY-MM-DD)"),
    db: Session = Depends(get_db),
):
    return service.get_sales_report(db, start_date=start_date, end_date=end_date)


@router.get(
    "/top-items",
    response_model=list[TopSellingMenuItem],
    dependencies=[Depends(require_roles([RoleEnum.ADMIN, RoleEnum.CASHIER]))],
)
def get_top_selling_items(
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db),
):
    return service.get_top_selling_items(db, limit=limit)
