from fastapi import FastAPI

from app.core.database import Base, engine

from app.models.user import User
from app.models.employee import Employee
from app.models.department import Department
from app.models.salary_structure import SalaryStructure

from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router
from app.routers.employee_router import router as employee_router
from app.routers.attendance_router import router as attendance_router
from app.routers.payroll_router import router as payroll_router
from app.routers.department_router import router as department_router
from app.routers.salary_structure_router import router as salary_structure_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(employee_router)
app.include_router(attendance_router)
app.include_router(payroll_router)
app.include_router(department_router)
app.include_router(salary_structure_router)

@app.get("/")
def home():
    return {
        "message": "HRMS Backend Running Successfully"
    }