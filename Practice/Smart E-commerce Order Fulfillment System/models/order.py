from pydantic import BaseModel  

class OrderItem(BaseModel): 
    product_id: int 
    quantity: int

class CreateOrder (BaseModel)  : 
    customer_name: str 
    items: list[OrderItem]

class OrderResponse (BaseModel)  : 
    order_id: int
    customer_name: str
    items: list[OrderItem]
    total_amount: float
    status: str