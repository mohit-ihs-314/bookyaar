from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    Float
)

from app.core.database import Base

class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(String, unique=True, nullable=False)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    department = Column(String, nullable=False)

    designation = Column(String, nullable=False)

    joining_date = Column(Date, nullable=False)

    base_salary = Column(Float, nullable=False)

    salary_type = Column(String, nullable=False)

    is_active = Column(Boolean, default=True)