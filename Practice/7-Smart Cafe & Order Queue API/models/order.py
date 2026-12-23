from typing import Literal

from pydantic import BaseModel   , Field

class MenuItemCreate(BaseModel) : 
    name  : str  = Field(... , min_length= 1  , max_length= 100 , description="menu item name")
    price : float  = Field(... , gt= 0 , description="menu item price")  
    stock : int  = Field (...,default= 0 , ge= 0, description="menu item price")


class OrderCreate (BaseModel) : 
    customer_name : str  = Field (... , min_length= 1 , max_length=100 , description= "customer name")
    item_id : int  = Field (... , gt=  0 , description= "Order Item id ")
    quantity : int  = Field(... , gt= 0 , description="Order Count")

class OrderStatusUpdate(BaseModel) : 
    status : Literal["preparing", "ready", "cancelled"]  = Field ( 
        ... ,description= "order status ('preparing', 'ready', वा 'cancelled')"
    )