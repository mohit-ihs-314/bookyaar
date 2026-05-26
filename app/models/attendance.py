from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    Date,
    DateTime,
    Float,
    Boolean
)

from sqlalchemy.orm import relationship

from datetime import datetime

from app.core.database import Base

class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id")
    )

    attendance_date = Column(
        Date,
        nullable=False
    )

    check_in = Column(DateTime)

    check_out = Column(DateTime)

    working_hours = Column(Float, default=0)

    is_late = Column(Boolean, default=False)

    is_half_day = Column(Boolean, default=False)

    overtime_hours = Column(Float, default=0)

    employee = relationship("Employee")