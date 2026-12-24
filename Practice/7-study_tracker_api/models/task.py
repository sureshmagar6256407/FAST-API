from pydantic import BaseModel , Field 

class TaskCreate(BaseModel) : 
    title : str = Field (...,gt=1  ,description="Title name")
    subject : str  = Field (...,gt= 1 , description="Subject Name")

class TaskUpdate (BaseModel) : 
    done : bool 


class TaskResponse(BaseModel): 
    id: int 
    title: str 
    subject: str
    done: bool