from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy import or_
from fastapi.responses import JSONResponse
from app.models.user import User
# from sqlalchemy import text
from app.core.security import hash_password


def create_user(
    db: Session,
    name: str,
    email: str,
    password: str
):
    existing_user = (
        db.query(User).filter(User.email == email).first()
    )

    # result = db.execute(
    #     text("""
    #         SELECT *
    #         FROM users
    #         WHERE email = :email
    #         LIMIT 1
    #     """),
    #     {"email": email}
    # )

    # existing_user = result.fetchone()

    if existing_user:
        # raise HTTPException(
        #     status_code=400,
        #     detail="Email already exists"
        # )
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Email already exists",
                "data": None   
            }
        )

    user = User(
        name=name,
        email=email,
        password=hash_password(password)
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return user

def get_all_users(
    db: Session,
    page: int,
    limit: int
):
    offset = (page - 1) * limit

    return (
        db.query(User)
        .offset(offset)
        .limit(limit)
        .all()
    )

def get_user_by_id(
    db: Session,
    user_id: int
):
    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

def update_user(db: Session, user_id: int, payload):

    user = get_user_by_id(db, user_id)

    if payload.name is not None:
        user.name = payload.name

    if payload.role is not None:
        user.role = payload.role

    if payload.is_active is not None:
        user.is_active = payload.is_active

    db.commit()
    db.refresh(user)

    return user

def delete_user(db: Session, user_id: int):

    user = get_user_by_id(db, user_id)

    db.delete(user)
    db.commit()

    return {"message": "User deleted"}