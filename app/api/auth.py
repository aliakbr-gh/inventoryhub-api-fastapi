from fastapi import APIRouter
from fastapi import Depends
from app.dependencies.get_current_user import get_current_user
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.auth import LoginRequest

from app.services.auth_service import (
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db)
):
    return login_user(
        db,
        payload.email,
        payload.password
    )

@router.get("/me")
def me(
    current_user = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }