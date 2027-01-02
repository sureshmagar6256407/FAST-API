from pydantic import BaseModel  , Field  
from typing import Literal 

class Bookings(BaseModel) : 
    customer_id : int  
    route_id : int  
    seat_number  : int = Field (... , gt=1 , le= 50)
    total_amount  : float  = Field (... , gt=1000)
    status : Literal["PENDING" ,"COMPLETED"]


