from pydantic import BaseModel, Field
from datetime import datetime

class Route(BaseModel):
    bus_id: int = Field(..., description="ID of the bus")
    source : str  = Field (... , min_length= 1 , max_length=50 )
    destination : str  = Field (... , min_length= 1 , max_length=50)
    departure_time : datetime
    arrival_time : datetime = Field(... , description="Arrival Time")  


