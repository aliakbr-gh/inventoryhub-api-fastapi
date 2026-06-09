from fastapi import APIRouter
from fastapi import Depends
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import (UserCreate, UserResponse)
from app.dependencies.get_current_user import require_roles
from app.services.user_service import create_user, get_all_users
from app.core.database import get_db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=UserResponse)
def register_user(payload: UserCreate, db: Session = Depends(get_db)):
    return create_user(
        db, 
        payload.name,
        payload.email,
        payload.password
    )

@router.get("/admin")
def testAdmin(
    _: User = Depends(
        require_roles("admin")
    )
):
    return {"message": "adminroute"}

@router.get("/")
def get_users(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return get_all_users(
        db,
        page,
        limit
    )