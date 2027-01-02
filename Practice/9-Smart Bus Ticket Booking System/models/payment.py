from  pydantic import BaseModel , Field 
from typing import Literal  

class Payments (BaseModel)  : 
    booking_id : int  
    amount: float  
    payment_method  : Literal["CASH" ,"MOBILE BANKING" ,"ESEWA"]
    status : Literal ["PENDING" ,"COMPLETED"]