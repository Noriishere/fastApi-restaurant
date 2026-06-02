from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.get("/")
def index():
    return {"message": "List Users"}

@router.get("/{id}")
def show(id: int):
    return {"id": id}