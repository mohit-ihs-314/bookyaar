from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.salary_structure import (
    SalaryStructure
)

from app.schemas.salary_structure_schema import (
    SalaryStructureCreate
)

from app.middleware.auth_middleware import (
    role_required
)

router = APIRouter(
    prefix="/salary-structure",
    tags=["Salary Structure"]
)

@router.post("/")
def create_salary_structure(
    salary_data: SalaryStructureCreate,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employee = db.query(Employee).filter(
        Employee.id == salary_data.employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    structure = SalaryStructure(
        employee_id=salary_data.employee_id,
        basic_salary=salary_data.basic_salary,
        hra=salary_data.hra,
        allowances=salary_data.allowances,
        deductions=salary_data.deductions,
        salary_type=salary_data.salary_type
    )

    db.add(structure)

    db.commit()

    return {
        "message": "Salary structure created successfully"
    }


@router.get("/")
def get_salary_structures(
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    return db.query(SalaryStructure).all()