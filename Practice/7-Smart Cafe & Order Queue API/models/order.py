from typing import Literal

from pydantic import BaseModel  

class MenuItemCreate(BaseModel) : 
    name  : str  
    price : float  
    stock : int 


class OrderCreate (BaseModel) : 
    customer_name : str  
    item_id : int  
    quantity : int

class OrderStatusUpdate(BaseModel) : 
    status : Literal["preparing", "ready", "cancelled"]