
from pydantic import BaseModel  


class ProductCreate  (BaseModel) : 
    name: str 
    price: float 
    stock: int 
    category: str

class ProductUpdate (BaseModel) : 
    name : str | None = None  
    price : float | None = None  
    stock : int  | None = None 
    category  : str | None = None  

class ProductResponse   (BaseModel)  : 
    id: int 
    name: str 
    price: float 
    stock: int 
    category: str