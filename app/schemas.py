from pydantic import BaseModel, Field


class LoanRequest(BaseModel):
    age: int = Field(..., gt=18, lt=100)
    income: float = Field(..., gt=0)
    credit_score: int = Field(..., ge=300, le=850)
    loan_amount: float = Field(..., gt=0)


class LoanResponse(BaseModel):
    approved: bool
    confidence: float
    message: str


class PredictionHistoryResponse(BaseModel):
    id: int
    age: int
    income: float
    credit_score: int
    loan_amount: float
    approved: bool
    confidence: float

    class Config:
        from_attributes = True


class AddRequest(BaseModel):
    first_number: int
    second_number: int


class AddResponse(BaseModel):
    first_number: int
    second_number: int
    result: int