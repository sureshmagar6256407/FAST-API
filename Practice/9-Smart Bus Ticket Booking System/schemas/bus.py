from pydantic import  BaseModel , Field

class Bus(BaseModel) :  
    bus_name  : str = Field(... , min_length=1 , max_length=50) 
    bus_number  : str = Field (... , min_length=1 , max_length= 100)
    total_seats : int = Field (... , gt=1 , le=50)
    is_active : bool
    
    
 
