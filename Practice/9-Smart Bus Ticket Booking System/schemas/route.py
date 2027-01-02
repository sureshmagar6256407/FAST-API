from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class RouteCreate(BaseModel):
    bus_id: int = Field(..., gt=0, description="ID of the bus")
    source: str = Field(..., min_length=1, max_length=50)
    destination: str = Field(..., min_length=1, max_length=50)
    departure_time: Optional[datetime] = None
    arrival_time: Optional[datetime] = Field(None, description="Arrival Time")

class RouteUpdate(BaseModel):
    bus_id: Optional[int] = Field(None, gt=0)
    source: Optional[str] = Field(None, min_length=1, max_length=50)
    destination: Optional[str] = Field(None, min_length=1, max_length=50)
    departure_time: Optional[datetime] = None
    arrival_time: Optional[datetime] = None

class RouteResponse(RouteCreate):
    id: int
