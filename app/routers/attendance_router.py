from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from datetime import (
    datetime,
    date,
    time
)

from app.core.database import get_db

from app.models.attendance import Attendance
from app.models.employee import Employee

from app.middleware.auth_middleware import (
    role_required
)

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)

OFFICE_START = time(10, 0)
LATE_AFTER = time(10, 15)

# CHECK-IN
@router.post("/check-in")
def check_in(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    today = date.today()

    if today > date.today():

        raise HTTPException(
            status_code=400,
            detail="Future attendance not allowed"
        )

    existing_attendance = db.query(Attendance).filter(
        Attendance.employee_id == employee_id,
        Attendance.attendance_date == today
    ).first()

    if existing_attendance:

        raise HTTPException(
            status_code=400,
            detail="Already checked in today"
        )

    current_time = datetime.now()

    is_late = current_time.time() > LATE_AFTER

    attendance = Attendance(
        employee_id=employee_id,
        attendance_date=today,
        check_in=current_time,
        is_late=is_late
    )

    db.add(attendance)

    db.commit()

    return {
        "message": "Check-in successful",
        "late": is_late
    }


# CHECK-OUT
@router.post("/check-out")
def check_out(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    today = date.today()

    attendance = db.query(Attendance).filter(
        Attendance.employee_id == employee_id,
        Attendance.attendance_date == today
    ).first()

    if not attendance:

        raise HTTPException(
            status_code=404,
            detail="Check-in not found"
        )

    if attendance.check_out:

        raise HTTPException(
            status_code=400,
            detail="Already checked out"
        )

    current_time = datetime.now()

    attendance.check_out = current_time

    total_seconds = (
        attendance.check_out -
        attendance.check_in
    ).total_seconds()

    working_hours = total_seconds / 3600

    attendance.working_hours = round(
        working_hours,
        2
    )

    # HALF DAY
    if working_hours < 4:

        attendance.is_half_day = True

    # OVERTIME
    if working_hours > 8:

        attendance.overtime_hours = round(
            working_hours - 8,
            2
        )

    db.commit()

    return {
        "message": "Check-out successful",
        "working_hours": attendance.working_hours,
        "half_day": attendance.is_half_day,
        "overtime_hours": attendance.overtime_hours
    }


# ATTENDANCE HISTORY
@router.get("/history/{employee_id}")
def attendance_history(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    records = db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).all()

    return records

@router.get("/my-history")
def my_attendance_history(
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["employee"])
    )
):

    employee = db.query(Employee).filter(
        Employee.email == current_user.email
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee record not found"
        )

    records = db.query(Attendance).filter(
        Attendance.employee_id == employee.id
    ).all()

    return records

@router.put("/correction/{attendance_id}")
def attendance_correction(
    attendance_id: int,
    check_in: datetime,
    check_out: datetime,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:

        raise HTTPException(
            status_code=404,
            detail="Attendance not found"
        )

    if check_out <= check_in:

        raise HTTPException(
            status_code=400,
            detail="Invalid check-out time"
        )

    attendance.check_in = check_in
    attendance.check_out = check_out

    total_seconds = (
        check_out - check_in
    ).total_seconds()

    working_hours = total_seconds / 3600

    attendance.working_hours = round(
        working_hours,
        2
    )

    attendance.is_half_day = (
        working_hours < 4
    )

    MAX_OVERTIME_HOURS = 4

    if working_hours > 8:

        overtime = working_hours - 8

        if overtime > MAX_OVERTIME_HOURS:

            overtime = MAX_OVERTIME_HOURS

        attendance.overtime_hours = round(
            overtime,
            2
        )

    else:

        attendance.overtime_hours = 0

    db.commit()

    return {
        "message": "Attendance corrected successfully"
    }

@router.get("/monthly-summary/{employee_id}")
def monthly_summary(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(
        role_required(["admin", "hr"])
    )
):

    records = db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).all()

    total_present = len(records)

    total_late = len([
        record for record in records
        if record.is_late
    ])

    total_overtime = sum([
        record.overtime_hours
        for record in records
    ])

    total_half_days = len([
        record for record in records
        if record.is_half_day
    ])

    return {
        "employee_id": employee_id,
        "present_days": total_present,
        "late_marks": total_late,
        "half_days": total_half_days,
        "overtime_hours": total_overtime
    }