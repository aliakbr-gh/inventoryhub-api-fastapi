
from app.models.user import User
from fastapi import Depends, HTTPException
from app.dependencies.get_current_user import get_current_user

def require_roles(*roles):
    def role_checker(
        current_user: User = Depends(get_current_user)
    ):
        if current_user.role not in roles:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        return current_user

    return role_checker