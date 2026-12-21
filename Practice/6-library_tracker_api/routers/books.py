from fastapi import APIRouter  , HTTPException 
from data.store  import books    
from  models.book import BookCreate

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

