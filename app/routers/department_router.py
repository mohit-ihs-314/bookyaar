from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.department import Department

from app.schemas.department_schema import (
    DepartmentCreate
)

from app.middleware.auth_middleware import (
    role_required
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)

@router.post("/")
def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    existing_department = db.query(
        Department
    ).filter(
        Department.name == department.name
    ).first()

    if existing_department:

        raise HTTPException(
            status_code=400,
            detail="Department already exists"
        )

    new_department = Department(
        name=department.name
    )

    db.add(new_department)

    db.commit()

    return {
        "message": "Department created successfully"
    }


@router.get("/")
def get_departments(
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    return db.query(Department).all()