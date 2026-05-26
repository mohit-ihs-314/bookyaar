from pydantic import BaseModel, EmailStr
from datetime import date

class EmployeeCreate(BaseModel):

    employee_id: str
    name: str
    email: EmailStr
    department: str
    designation: str
    joining_date: date
    base_salary: float
    salary_type: str


class EmployeeUpdate(BaseModel):

    name: str
    department: str
    designation: str
    base_salary: float
    salary_type: str