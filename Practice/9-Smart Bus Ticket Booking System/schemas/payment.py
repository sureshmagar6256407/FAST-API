from pydantic import BaseModel, Field
from typing import Literal

class PaymentCreate(BaseModel):
    booking_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0)
    payment_method: Literal["CASH", "MOBILE BANKING", "ESEWA"]

class PaymentVerify(BaseModel):
    status: Literal["PENDING", "COMPLETED"]

class PaymentResponse(PaymentCreate):
    id: int
    status: Literal["PENDING", "COMPLETED"]
