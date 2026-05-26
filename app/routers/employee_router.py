from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate
)

from app.middleware.auth_middleware import (
    role_required
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)

# CREATE EMPLOYEE
@router.post("/")
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    existing_employee = db.query(Employee).filter(
        Employee.email == employee.email
    ).first()

    if existing_employee:

        raise HTTPException(
            status_code=400,
            detail="Employee already exists"
        )

    new_employee = Employee(
        employee_id=employee.employee_id,
        name=employee.name,
        email=employee.email,
        department=employee.department,
        designation=employee.designation,
        joining_date=employee.joining_date,
        base_salary=employee.base_salary,
        salary_type=employee.salary_type
    )

    db.add(new_employee)

    db.commit()

    db.refresh(new_employee)

    return {
        "message": "Employee created successfully"
    }


# GET ALL EMPLOYEES
@router.get("/")
def get_employees(
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employees = db.query(Employee).all()

    return employees


# GET SINGLE EMPLOYEE
@router.get("/{employee_id}")
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# UPDATE EMPLOYEE
@router.put("/{employee_id}")
def update_employee(
    employee_id: int,
    updated_data: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.name = updated_data.name
    employee.department = updated_data.department
    employee.designation = updated_data.designation
    employee.base_salary = updated_data.base_salary
    employee.salary_type = updated_data.salary_type

    db.commit()

    return {
        "message": "Employee updated successfully"
    }


# DEACTIVATE EMPLOYEE
@router.delete("/{employee_id}")
def deactivate_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin"])
    )
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.is_active = False

    db.commit()

    return {
        "message": "Employee deactivated successfully"
    }