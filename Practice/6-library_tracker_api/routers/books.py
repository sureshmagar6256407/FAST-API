from fastapi import APIRouter  , HTTPException  , BackgroundTasks 
from data.store  import books    
from  models.book import BookCreate , BorrowRequest    
from   services.library_service import is_book_available   ,borrow_book_copy  , return_book_copy   , fetch_book_quote 
from datetime import datetime 


router = APIRouter  ( 
    prefix="/books" , 
    tags=["Books"]
)  

@router.get("/")
def get_books () : 
    if not books : 
        raise HTTPException ( 
            status_code= 404 , 
            detail="Sorry the book not found"
        ) 
    return books 


@router.get("/{book_id}")
def get_book(book_id: int) : 
    book  = books.get(book_id)
    if book is None :  
        raise HTTPException ( 
            status_code= 404 , 
            detail= f"with {book_id} not found"
        )  
    return book


@router.post("/", status_code=201)
def add_book(payload: BookCreate)  :   
    if payload.title.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the title not be Empty"
        )  

    if payload.author.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Ensure that the author not be empty"
        )  
    if payload.copies < 0 : 
        raise HTTPException ( 
            status_code= 400  
            ,detail= "sorry the copies must be positive number"
        )

    new_id = max (books.keys() , default= 0) + 1   
    books[new_id] = { 
        **payload.model_dump()  
        ,"available" : payload.copies
    }   

    return { 
        "id" : new_id  ,  
        **books[new_id]
    } 


def write_audit_log(book_id: int, student_name: str):   
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("borrow_audit.log", "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] Book ID {book_id} borrowed by {student_name}\n")

@router.post("/borrow")
def borrow_book(payload: BorrowRequest, background_tasks: BackgroundTasks)  :
    if payload.book_id not in books: 
        raise HTTPException(
            status_code= 404 , detail= f"with {payload.book_id} id not found"
            )  
    if not is_book_available(payload.book_id) : 
        raise HTTPException(status_code=400, detail="Book is currently not available")  

    result  = borrow_book_copy(payload.book_id , payload.student_name)  
    background_tasks.add_task(write_audit_log ,payload.book_id , payload.student_name)
    
    return {
        "message": "Book borrowed successfully",
        "data": result,
    }


@router.post("/{book_id}/return")  
def return_book(book_id: int) : 
    if book_id not in books : 
        raise HTTPException (  

            status_code= 404    , 
            detail= f"with {book_id} not found"  
        )    

    result   = return_book_copy(book_id)
    return result  


@router.get("/quote/daily")  
async def get_daily_reading_quote() : 
    data  = await fetch_book_quote  ()
    return data 