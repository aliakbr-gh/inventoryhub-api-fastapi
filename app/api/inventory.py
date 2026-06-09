from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services import product_service
from app.schemas.product_schema import ProductCreate
from app.dependencies.require_roles import require_roles

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.post("/products")
def create_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
    # user = Depends(require_roles("admin"))
):
    return product_service.create_product(db, payload.dict())

@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    return product_service.get_products(db)

@router.post("/stock/in/{product_id}")
def add_stock(
    product_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    # user = Depends(require_roles("admin"))
):
    return product_service.add_stock(db, product_id, quantity, user.id)

@router.post("/stock/out/{product_id}")
def remove_stock(
    product_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    user = Depends(require_roles("admin"))
):
    return product_service.remove_stock(db, product_id, quantity, user.id)