from pydantic import BaseModel , Field     

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length= 100 , description="Product name")
    sku: str = Field(..., min_length=1, max_length= 50, description="Product sku")
    unit_price: float = Field(..., gt=0, description="Product unit_price")
    stock_qty: int = Field(default=0, ge=0, description="Product stock quantity")

class ProductStockUpdate(BaseModel) : 
    delta_qty : int   = Field(... , ge=0)



class ProductResponse(BaseModel) : 
    id  : int  
    name  : str 
    sku  : str  
    unit_price  : float  
    stock_qty : int  
