from data.store import books , borrow_logs   
import httpx   


def is_book_available(book_id: int)  :   
    book   = books.get(book_id)

    if book is None or book["available"] <= 0 : 
        return False  
    return True  


def borrow_book_copy(book_id: int, student_name: str) : 
    book  = books.get (book_id)  

    if book is None or book["available"] <= 0 : 
        return "Sorry, book not available"  

    book["available"] -=1  
    data  = {"book_id": book_id, "student_name": student_name}     
    borrow_logs.append(data)
    return borrow_logs


def return_book_copy(book_id: int) : 
    book  = books.get(book_id)

    if book is None : 
        return f"Sorry, we do not have book ID {book_id}"

    if book["available"] >= book["copies"]:
        return "All copies of this book have already been returned"

    book["available"] += 1 
    return book


async def  fetch_book_quote() :   
    url = "https://dummyjson.com/quotes/1"  

    async with httpx.AsyncClient(timeout  = 15.0) as client : 
        response    = await client.get(url)  
        data  = response.json() 

        return {"quote": data["quote"], "author": data["author"]}
