from  pydantic import BaseModel  

class PaymentCreate (BaseModel):
    order_id: int
    amount: float
    method: str


class PaymentResponse (BaseModel) : 
    payment_id: int
    order_id: int
    amount: float
    status: str