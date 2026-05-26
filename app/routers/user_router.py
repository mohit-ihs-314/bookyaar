from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.user import User

from fastapi import HTTPException

from app.middleware.auth_middleware import (
    get_current_user,
    role_required
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/me")
def get_me(
    current_user = Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }


@router.get("/admin-dashboard")
def admin_dashboard(
    current_user = Depends(
        role_required(["admin"])
    )
):

    return {
        "message": f"Welcome Admin {current_user.name}"
    }


@router.get("/hr-dashboard")
def hr_dashboard(
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    return {
        "message": f"Welcome HR {current_user.name}"
    }


@router.get("/employee-dashboard")
def employee_dashboard(
    current_user = Depends(
        role_required(["employee"])
    )
):

    return {
        "message": f"Welcome Employee {current_user.name}"
    }

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # HR CANNOT DELETE ADMIN
    if (
        current_user.role == "hr"
        and user.role == "admin"
    ):

        raise HTTPException(
            status_code=403,
            detail="HR cannot delete Admin"
        )

    db.delete(user)

    db.commit()

    return {
        "message": "User deleted successfully"
    }