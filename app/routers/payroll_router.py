from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from fastapi.responses import FileResponse

from app.utils.payslip_generator import (
    generate_payslip
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.payroll import Payroll

from app.schemas.payroll_schema import PayrollCreate

from app.middleware.auth_middleware import (
    role_required
)

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll"]
)

LATE_DEDUCTION = 200
OVERTIME_RATE = 100


@router.post("/generate")
def generate_payroll(
    payroll_data: PayrollCreate,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employee = db.query(Employee).filter(
        Employee.id == payroll_data.employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    existing_payroll = db.query(Payroll).filter(
        Payroll.employee_id == payroll_data.employee_id,
        Payroll.month == payroll_data.month
    ).first()

    if existing_payroll:

        raise HTTPException(
            status_code=400,
            detail="Payroll already generated"
        )

    attendance_records = db.query(Attendance).filter(
        Attendance.employee_id == payroll_data.employee_id
    ).all()

    present_days = len(attendance_records)

    leave_count = 26 - present_days

    if leave_count < 0:

        leave_count = 0

    late_marks = len([
        record for record in attendance_records
        if record.is_late
    ])

    overtime_hours = sum([
        record.overtime_hours
        for record in attendance_records
    ])

    deductions = late_marks * LATE_DEDUCTION

    overtime_amount = overtime_hours * OVERTIME_RATE

    final_salary = (
        employee.base_salary
        - deductions
        + overtime_amount
        + payroll_data.bonuses
    )

    if final_salary < 0:

        final_salary = 0

    payroll = Payroll(
        employee_id=employee.id,
        month=payroll_data.month,
        working_days=26,
        present_days=present_days,
        late_marks=late_marks,
        overtime_hours=overtime_hours,
        deductions=deductions,
        bonuses=payroll_data.bonuses,
        leave_count=leave_count,
        final_salary=final_salary
    )

    db.add(payroll)

    db.commit()

    return {
        "employee": employee.name,
        "month": payroll.month,
        "working_days": payroll.working_days,
        "present_days": payroll.present_days,
        "late_marks": payroll.late_marks,
        "overtime_hours": payroll.overtime_hours,
        "deductions": payroll.deductions,
        "leave_count": payroll.leave_count,
        "final_salary": payroll.final_salary
    }


@router.get("/history")
def payroll_history(
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    payrolls = db.query(Payroll).all()

    return payrolls

@router.get("/payslip/{payroll_id}")
def download_payslip(
    payroll_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    payroll = db.query(Payroll).filter(
        Payroll.id == payroll_id
    ).first()

    if not payroll:

        raise HTTPException(
            status_code=404,
            detail="Payroll not found"
        )

    employee = db.query(Employee).filter(
        Employee.id == payroll.employee_id
    ).first()

    pdf_path = generate_payslip(
        employee,
        payroll
    )

    return FileResponse(
        path=pdf_path,
        filename=pdf_path.split("/")[-1],
        media_type='application/pdf'
    )