from pydantic import BaseModel  

class BookCreate (BaseModel) : 
    title  : str  
    author : str  
    copies : int  

class BookUpdate (BaseModel) : 
    title : str  | None = None 
    author  : str | None = None  
    copies : int | None = None  

class BorrowRequest(BaseModel) : 
    book_id: int 
    student_name: str