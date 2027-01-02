from pydantic import BaseModel, Field
from typing import Optional

class BusCreate(BaseModel):
    bus_name: str = Field(..., min_length=1, max_length=50)
    bus_number: str = Field(..., min_length=1, max_length=100)
    total_seats: int = Field(..., ge=1, le=50)
    is_active: bool = True

class BusUpdate(BaseModel):
    bus_name: Optional[str] = Field(None, min_length=1, max_length=50)
    bus_number: Optional[str] = Field(None, min_length=1, max_length=100)
    total_seats: Optional[int] = Field(None, ge=1, le=50)
    is_active: Optional[bool] = None

class BusResponse(BusCreate):
    id: int
