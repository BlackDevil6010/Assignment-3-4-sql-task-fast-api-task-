from pydantic import BaseModel

class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float

    class Config:
        orm_mode = True
