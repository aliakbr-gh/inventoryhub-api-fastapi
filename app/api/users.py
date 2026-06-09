from fastapi import APIRouter
from fastapi import Depends
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import (UserCreate, UserResponse)
from app.dependencies.get_current_user import require_roles
from app.services.user_service import create_user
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