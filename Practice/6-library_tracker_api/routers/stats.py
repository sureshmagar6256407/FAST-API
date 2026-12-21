from fastapi import APIRouter    
from data.store import  books , borrow_logs 


router  = APIRouter( 
    prefix="/stats",
    tags=["Stats"]
)  


@router.get("/summary")
def  get_library_summary() :   
    total_books = len(books)
    total_copies   = sum(book["copies"] for book in books.values())
    available_copies = [book["available"] for book in books.values()]
    total_borrows = len(borrow_logs)  

    return {
        "total_books": total_books,
        "total_copies": total_copies,
        "available_copies": available_copies,
        "total_borrows": total_borrows,
    }
