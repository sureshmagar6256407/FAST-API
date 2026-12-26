from pydantic import  BaseModel , Field 
from typing import Literal  
from datetime import datetime


class InvoiceCreate(BaseModel):
    customer_name: str = Field(..., min_length=1,max_length=100 ,  description="Invoice customer name")
    product_id: int = Field(... ,gt=0 , description="Invoice product_id")
    quantity: int = Field(..., gt=0, description="Invoice quantity")



class InvoiceStatusUpdate(BaseModel) : 
    status  : Literal["paid" , 'cancelled']


class InvoiceResponse (BaseModel) :  
    id : int 
    customer_name  : str  
    product_id : int  
    quantity : int   
    status : str  
    created_at: datetime | None = None
    total_amount : float  
    
