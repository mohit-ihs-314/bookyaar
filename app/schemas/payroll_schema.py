from pydantic import BaseModel

class PayrollCreate(BaseModel):

    employee_id: int

    month: str

    bonuses: float = 0