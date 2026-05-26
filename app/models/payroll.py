from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.core.database import Base

class Payroll(Base):

    __tablename__ = "payrolls"

    id = Column(Integer, primary_key=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id")
    )

    month = Column(String, nullable=False)

    working_days = Column(Integer)

    present_days = Column(Integer)

    leave_count = Column(Integer)

    late_marks = Column(Integer)

    overtime_hours = Column(Float)

    deductions = Column(Float)

    bonuses = Column(Float)

    final_salary = Column(Float)

    employee = relationship("Employee")