from pydantic import BaseModel, Field
from typing import Literal

class BookingCreate(BaseModel):
    customer_id: int = Field(..., gt=0)
    route_id: int = Field(..., gt=0)
    seat_number: int = Field(..., ge=1, le=50)
    total_amount: float = Field(..., gt=0)

class BookingStatusUpdate(BaseModel):
    status: Literal["PENDING", "COMPLETED"]

class BookingResponse(BookingCreate):
    id: int
    status: Literal["PENDING", "COMPLETED"]
