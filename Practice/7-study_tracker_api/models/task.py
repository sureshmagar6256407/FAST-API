from pydantic import BaseModel , Field 

class TaskCreate(BaseModel) : 
    title : str = Field (...,min_length=1 , max_length= 100 ,description="Title name")
    subject : str  = Field (...,min_length=1 , max_length=250, description="Subject Name")

class TaskUpdate (BaseModel) : 
    done : bool 


class TaskResponse(BaseModel): 
    id: int 
    title: str 
    subject: str
    done: bool