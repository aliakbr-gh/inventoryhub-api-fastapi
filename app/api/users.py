from fastapi import APIRouter
from fastapi import Depends
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import (UserCreate, UserResponse)
from app.dependencies.require_roles import require_roles
from app.services.user_service import create_user, get_all_users, get_user_by_id, update_user, delete_user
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

@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = get_user_by_id(
        db,
        user_id
    )

    return user

@router.put("/{user_id}", response_model=UserResponse)
def update(
    user_id: int,
    payload: UserCreate,
    db: Session = Depends(get_db),
    # current_user = Depends(require_roles("admin"))
):
    return update_user(db, user_id, payload)

@router.delete("/{user_id}")
def remove(
    user_id: int,
    db: Session = Depends(get_db),
    # current_user = Depends(require_roles("admin"))
):
    return delete_user(db, user_id)