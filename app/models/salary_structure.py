from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey
)

from app.core.database import Base

class SalaryStructure(Base):

    __tablename__ = "salary_structures"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    employee_id = Column(
        Integer,
        ForeignKey("employees.id")
    )

    basic_salary = Column(Float)

    hra = Column(Float)

    allowances = Column(Float)

    deductions = Column(Float)

    salary_type = Column(String)