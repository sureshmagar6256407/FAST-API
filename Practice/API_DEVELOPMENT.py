# from fastapi import FastAPI   
# app  = FastAPI()

# @app.get("/students") 
# def get_customer ()  : 
#     return { 
#         "students":["Ram","Sita","Hari"]
#     }


# from fastapi import FastAPI  
# app = FastAPI()

# @app.get("/students/{student_id}")
# def get_studentInfo  (student_id:int) : 
#     if student_id == 5 : 
#         return { 
#             "student_id" : student_id , 
#             "message" : "student found"
#         }
#     else  : 
#         return { 
#             "message" : "no student here"
#         }


# from fastapi import FastAPI 
# app = FastAPI()

# @app.get("/students")
# def response (city : str) : 
#     return { 
#         "city" : city , 
#         "message":f"student from {city}"
#     }



# from fastapi import FastAPI 
# app = FastAPI()

# @app.get("/students/{student_id}")
# def response ( student_id:int,details : bool) : 
#     return { 
#         "Student_id": student_id , 
#         "details" : details
#     }


# from fastapi  import FastAPI  
# from pydantic import BaseModel  

# app = FastAPI()

# class Students(BaseModel) : 
#     name : str  
#     age : int  
#     city : str

# @app.post("/students")
# def showInfo (student:Students) : 
#     return { 
#         "name":student.name , 
#         "age" :student.age , 
#         "city" :student.city 
#     }


# from fastapi import FastAPI  
# from pydantic import BaseModel
# app  = FastAPI   ()

# class Student ( BaseModel) : 
#     name : str  
#     math : int
#     science:int
#     english : int  


# @app.post ("/students")
# def show_students  (student:Student) : 
#     Total = student.math + student.english + student.science 
#     return { 
#         "name" : student.name , 
#         "total": Total,
#         "average" :  Total/3
#     }


# from fastapi import FastAPI  
# app  = FastAPI()

# @app.get("/products")
# def mobile_details (category:str, min_price:int): 
#     return { 
#         "category" : category   , 
#         "min_price" : min_price
#     }




# from fastapi import FastAPI  
# app = FastAPI()

# @app.get("/employees/{employee_id}")
# def show_employee(employee_id:int,department : str) : 
#     return { 
#         "employee_id" : employee_id , 
#         "department":department
#     }



# from fastapi import FastAPI 
# from pydantic import BaseModel
# from typing import Optional
# app  =FastAPI()

# class StudentMangement(BaseModel) : 
#     name :str  
#     age : int 
#     marks  :int  
#     city:str  

# students_obj = [
#     {"student_id":1,"name":"ram","age":20,"city":"kathmandu","marks":75} ,
#     {"student_id":2,"name":"sita","age":21,"city":"butwal","marks":85} ,
    

# ]


# @app.get("/students")  
# def show_student (city:Optional[str] =None) : 
#     if city : 
#         filtered_students = [s for s in students_obj if s["city"].lower()==city.lower()]
#         return filtered_students
#     return students_obj

# @app.get("/students/{student_id}")
# def get_student_by_id (student_id:int): 
#     for student in students_obj : 
#         if student["student_id"] ==student_id : 
#             return student

#     raise ValueError("student not found")


# @app.post("/students")
# def create_student(student:StudentMangement) : 
#     new_id = len(students_obj) +1   

#     student_data = student.model_dump()
#     student_data["student_id"] = new_id  

#     students_obj.append(student_data)
#     return {"message" : "student added succesfully ","data":student_data}





# from typing import Optional
# from fastapi import FastAPI  
# from pydantic import BaseModel
# app = FastAPI()

# class Product_details(BaseModel) : 
#     name :str  
#     category:str  
#     price:float  
#     stock :int
#     id:int

# available_product =  [ 
#     {"id":1, "name":"Samsung Mobile" , "category":"Mobile", "price":55550 , "stock":10} , 
#     {"id":2, "name":"Charger" , "category":"Electronic", "price":1000, "stock":50}, 
#     {"id":3, "name":"Fan" , "category":"Electronic", "price":10000 , "stock":33}

# ]


# @app.get("/products")
# def get_products(category:Optional[str] =None) : 
#     if category : 
#             filtered_product  = [i  for i in available_product   if i["category"].lower() == category.lower()]
#             return filtered_product   
#     return  { 
#         "details" :available_product
#     }
    

# @app.get("/products/{product_id}")
# def path_para (product_id :int) : 
#     for pro in available_product : 
#         if pro["id"] == product_id : 
#             return pro  
        
#     raise ValueError ("student not found ")


    


# @app.post("/products")
# def add_products(product: Product_details):
#     new_id = len(available_product) + 1
#     product_data = product.model_dump()
#     product_data["id"] = new_id
#     available_product.append(product_data)
#     return {
#         "message": "product added successfully",
#         "data": product_data,
#     }


# from fastapi import FastAPI    
# from typing import Optional

# app  = FastAPI()


# students = [
#     {"id": 1, "name": "Ram", "city": "Kathmandu"},
#     {"id": 2, "name": "Sita", "city": "Butwal"},
#     {"id": 3, "name": "Hari", "city": "Kathmandu"}
# ]
# @app.get("/students") 
# def get_city_by  (city:Optional[str] |None =None):    
#     if city : 
#         filtered_city  = [c for c in students if c["city"].lower() == city.lower()]
#         return filtered_city  
#     return students



# from fastapi import FastAPI  
# app =FastAPI()

# students = [
#     {"id": 1, "name": "Ram", "city": "Kathmandu"},
#     {"id": 2, "name": "Sita", "city": "Butwal"},
#     {"id": 3, "name": "Hari", "city": "Kathmandu"}
# ]

# @app.get("/students/{student_id}")
# def get_byId  (student_id:int) : 
#     for id in students : 
#         if id["id"] == student_id  : 
#             return id  
#     return {"message":"student not found"}


# from fastapi import FastAPI 
# from pydantic import BaseModel
# app  = FastAPI ()

# class StudentDetails(BaseModel) : 
#     name:str
#     age:int  
#     city:str  

# students = []

# @app.post("/students")  
# def create_student  (student:StudentDetails) : 
#     new_student = student.model_dump()   
#     students.append(new_student)   
#     return { 
#         "message":"student added successfully" , 
#         "data" : new_student
#     }


# from fastapi import FastAPI  
# from typing import Optional
# app  = FastAPI()

# products = [
#     {"id": 1, "name": "Laptop", "category": "Electronic", "price": 80000},
#     {"id": 2, "name": "Samsung", "category": "Mobile", "price": 50000},
#     {"id": 3, "name": "iPhone", "category": "Mobile", "price": 120000}
# ]

# @app.get("/products")
# def get_byCat (category:Optional[str] | None = None) : 
#     if category : 
#         filtered_cate  = [c for c in products if c["category"].lower() == category.lower()]
#         return filtered_cate  
#     return products



# from fastapi import FastAPI  
# from typing import Optional
# app  = FastAPI()

# products = [
#     {"id": 1, "name": "Laptop", "category": "Electronic", "price": 80000},
#     {"id": 2, "name": "Samsung", "category": "Mobile", "price": 50000},
#     {"id": 3, "name": "iPhone", "category": "Mobile", "price": 120000}
# ]

# @app.get("/products/{product_id}")
# def get_product(product_id:int ) : 
#     for jin  in products : 
#         if jin["id"] == product_id : 
#             return jin   
#     return {"error" : "Product not found"}


# @app.get("/products")
# def get_queerry (category:Optional[str] |None =None): 
#     if category : 
#         filtered_category  = [c for c in products if c["category"].lower() == category.lower()]
#         return filtered_category
#     return products



# from fastapi import FastAPI 
# from pydantic import BaseModel  
# from typing import Optional 

# app  = FastAPI()

# class CreateEmployees(BaseModel):     
#     name:str  
#     department:str 
#     salary:float

# employees = [
#     {"id": 1, "name": "Ram", "department": "IT", "salary": 50000},
#     {"id": 2, "name": "Sita", "department": "HR", "salary": 45000},
#     {"id": 3, "name": "Hari", "department": "IT", "salary": 60000}
# ]

# @app.get("/employees")
# def get_byQu   (department:Optional[str] |None =None) : 
#     if not department : 
#         return employees 

#     filtered_dep  = [de for de in employees if department.lower() == de["department"].lower()]
#     return filtered_dep

# @app.get("/employees/{employee_id}")
# def get_bypath   (employee_id :int) : 
#     for i  in employees : 
#         if i["id"]  == employee_id : 
#             return i 
#     return {"message" : "no employee id has in"}

# @app.post("/employees")
# def create_employee(employee:CreateEmployees) : 
#     new_id  = len(employees) + 1  
#     new_emplyee = employee.model_dump ()
#     new_emplyee["id"]  = new_id  
#     employees.append(new_emplyee)
#     return { 
#         "status" : "the student added"  ,
#         "data" : new_emplyee
#     }




'''
from fastapi import FastAPI  
from typing import Optional
from pydantic import BaseModel
app  = FastAPI ( )

class  AddFood(BaseModel) : 
    name : str  
    category:str  
    price: int  
    available :bool  

foods = [
    {
        "id": 1,
        "name": "Chicken Momo",
        "category": "Momo",
        "price": 180,
        "available": True
    },
    {
        "id": 2,
        "name": "Veg Chowmein",
        "category": "Chowmein",
        "price": 150,
        "available": True
    },
    {
        "id": 3,
        "name": "Pizza",
        "category": "Pizza",
        "price": 450,
        "available": False
    },
    {
        "id": 4,
        "name": "Buff Momo",
        "category": "Momo",
        "price": 200,
        "available": True
    }
]


@app.get("/foods")
def get_food(category :Optional[str] = None ,available:Optional[bool] = None) : 
    filtered_foods  = foods  
    if category : 
        filtered_foods = [ 
            f for f in filtered_foods  
            if f["category"].lower() ==category.lower()
        ]
    if  available is not None  :  
        filtered_foods   = [ 
            f for f in filtered_foods  
            if f.get("available") == available
        ]
    return filtered_foods

@app.get("/foods/available")
def get_available () : 
    return [food for food in foods if food.get("available")]

@app.get("/foods/{food_id}")
def get_foodBy_id (food_id:int) : 
    for i in foods : 
        if i["id"] == food_id : 
            return i
    return {"message":"Food not found"}


@app.post("/foods")
def add_new_food(food:AddFood) : 
    food_id = len(foods)+1   
    new_food   = food.model_dump()
    new_food["id"] = food_id  
    foods.append (new_food)
    return new_food
'''





'''
from fastapi  import FastAPI  
from typing import Optional    
from pydantic import BaseModel


app  = FastAPI ()

class Patient(BaseModel) : 
    name : str 
    age : int 
    department : str  
    admitted: bool 

patients = [
    {
        "id": 1,
        "name": "Ram",
        "age": 25,
        "department": "Cardiology",
        "admitted": True
    },
    {
        "id": 2,
        "name": "Sita",
        "age": 32,
        "department": "Neurology",
        "admitted": False
    },
    {
        "id": 3,
        "name": "Hari",
        "age": 45,
        "department": "Cardiology",
        "admitted": True
    },
    {
        "id": 4,
        "name": "Gita",
        "age": 29,
        "department": "Orthopedic",
        "admitted": True
    }
]


@app.get("/patients")
def get_patients(department: Optional[str] =None,  admitted:Optional[bool] =None) : 
    filtered_patients = patients   
    if department : 
        filtered_patients = [  
            p for p in filtered_patients   
            if p["department"].lower()   == department.lower()   
        ]

    if admitted is not None :
        filtered_patients  = [  
            p for p in filtered_patients  
            if p.get("admitted")  == admitted 
        ]
    return filtered_patients




@app.get("/patients/{patient_id}")
def get_patient_by_id (patient_id : Optional[int] = None) : 
    for i  in patients : 
        if i["id"]  == patient_id : 
            return i  
    return {
    "message": "Patient not found"
     }


@app.post("/patients")   
def add_patient (patient:Patient) : 
    new_id = len(patients) + 1    
    new_patient  = patient.model_dump()
    new_patient["id"]  = new_id  
    patients.append(new_patient)
    return  new_patient  

'''




'''
from fastapi import FastAPI  
from typing import Optional  
from pydantic import BaseModel  


app = FastAPI ( )

class Order(BaseModel) : 
    customer: str   
    product:str 
    category :str  
    price :float  
    status :str


orders = [
    {
        "id": 1,
        "customer": "Ram",
        "product": "Laptop",
        "category": "Electronics",
        "price": 80000,
        "status": "Delivered"
    },
    {
        "id": 2,
        "customer": "Sita",
        "product": "Shoes",
        "category": "Fashion",
        "price": 5000,
        "status": "Pending"
    },
    {
        "id": 3,
        "customer": "Hari",
        "product": "Mobile",
        "category": "Electronics",
        "price": 50000,
        "status": "Delivered"
    },
    {
        "id": 4,
        "customer": "Gita",
        "product": "Bag",
        "category": "Fashion",
        "price": 3000,
        "status": "Cancelled"
    }
]




@app.get("/orders")
def get_orders(customer :Optional[str] = None, category:Optional[str] = None, status:Optional[str] =None) : 
    filtered_orders  = orders  
    if customer : 
        filtered_orders  = [  
            o for o  in filtered_orders  
            if o["customer"].lower()  == customer.lower()
        ]

    if category : 
        filtered_orders = [  
            o  for o in filtered_orders  
            if o["category"].lower() == category.lower()
        ]

    if status : 
        filtered_orders=  [ 
             o for o  in filtered_orders  
             if o["status"].lower() == status.lower()
        ]
    return filtered_orders



@app.post("/orders")
def add_order(order:Order) : 
    new_id  = len(orders) + 1  
    new_order = order.model_dump()
    new_order["id"]  = new_id  
    orders.append(new_order)
    return  { 
        "message":"Order created successfully" , 
        "data"  : new_order
    }

@app.get("/orders/customer/{customer_name}")
def get_orders_by_customer(customer_name:str) : 
    filtered_orders = [ 
        o for o in orders   
        if o["customer"].lower() == customer_name.lower()
    ]
    return filtered_orders

@app.get("/orders/{order_id}")
def get_order_by_id (order_id:int) : 
    for i in orders : 
        if i ["id"] == order_id  : 
            return i  
    return   { 
        "message" : "Order not found"
    }

'''



'''
from fastapi import FastAPI  ,HTTPException
from typing import Optional  
from pydantic import BaseModel  

app  = FastAPI()

class CreateBook(BaseModel) : 
    title:str  
    author : str   
    category :str  
    available:bool

books = [
  {"id": 1, "title": "Python Basics", "author": "Ram", "category": "Programming", "available": True},
  {"id": 2, "title": "Data Science", "author": "Sita", "category": "Programming", "available": False},
  {"id": 3, "title": "English Grammar", "author": "Hari", "category": "Education", "available": True},
  {"id": 4, "title": "Machine Learning", "author": "Ram", "category": "Programming", "available": True}

]

@app.get("/books")   
def get_books () :   
    if not books : 
        return  {"Not Book found" :[]}
    return books



@app.get("/books/filter")
def get_book_byquerry(category: Optional[str] = None, available: Optional[bool] = None): 
    filtered_books = books  

    if category is not None : 
        filtered_books = [b for b in filtered_books if b["category"].lower() == category.lower()]

    if available is not None :  
        filtered_books  = [b for b in filtered_books   if b["available"] == available ]

    if not filtered_books : 
        raise HTTPException ( 
            status_code=404 ,  
            detail= "No books found matching the criteria"
        )

    return filtered_books

    

@app.get("/books/{book_id}")
def get_bookby_id (book_id : int ) : 
    for book in books : 
        if book["id"]  == book_id : 
            return book    

    raise HTTPException(status_code=404 , detail="Book not found")



@app.post("/books")
def create_new_books(book:CreateBook) : 
    if book.title.strip() == ""  or book.author.strip() == "" or book.category.strip() == "": 
        raise HTTPException(
            status_code=400 , 
            detail= { 
                "message1" : "please ensure that the book title  , book category and book author must be provided not white space",
                "message2" : "please make sure when you write you cannot give the space in first "

            }
        )

    if books : 
        new_id   = books[-1]["id"] + 1 
    else  : 
        new_id = 1 

    new_book   = book.model_dump()
    new_book["id"]  = new_id
    books.append(new_book)
    return new_book
    
'''



'''
from fastapi import FastAPI  ,HTTPException  
from typing import Optional  
from pydantic import BaseModel  

app  = FastAPI ( )  

class SubmitAccount (BaseModel) : 
    name : str   
    balance :float  
    account_type: str   
    active : bool

accounts = [
    {"id": 1, "name": "Ram", "balance": 50000, "account_type": "Saving", "active": True},
    {"id": 2, "name": "Sita", "balance": 25000, "account_type": "Current", "active": True},
    {"id": 3, "name": "Hari", "balance": 0, "account_type": "Saving", "active": False},
    {"id": 4, "name": "Gita", "balance": 80000, "account_type": "Saving", "active": True}
]




@app.get("/accounts")
def get_accounts  () : 
    if not accounts : 
        raise HTTPException ( 
            status_code=404 ,   
            detail= "Account not Found"
        )
    return accounts


@app.get("/accounts/filter")  
def get_account_by_querry (name:Optional[str] =None  , account_type :Optional[str] =None , active:Optional[bool] = None) : 
    filtered_accounts   =  accounts  

    if name is not None  : 
        filtered_accounts  = [
            n for n  in filtered_accounts 
            if n["name"].lower() == name.lower()
        ]
    if account_type is not None : 
        filtered_accounts  = [
            at for at in filtered_accounts    
            if at["account_type"].lower()  == account_type.lower()
        ]  

    if active is not None    : 
        filtered_accounts   = [  
            b for b  in filtered_accounts  
            if b["active"]  == active
        ]

    if not filtered_accounts : 
        raise HTTPException  ( 
            status_code=404 , 
            detail="No account found"
        )
    
    return filtered_accounts
    



@app.get("/accounts/{account_id}")
def get_account_by_id (account_id :int) : 
    for   id in accounts : 
        if id["id"] == account_id : 
            return id  
    raise HTTPException ( 
        status_code=404 ,  
        detail="Account not found"
    )

@app.post("/accounts")
def post_account (account:SubmitAccount) : 
    if account.name.strip() == "" : 
        raise HTTPException  ( 
            status_code=400  , 
            detail= "please fill the form dont leave white space"
        )
    if account.balance  < 0 : 
        raise HTTPException ( 
            status_code=400 , 
            detail="The account balance most be positive number"
        )

    if accounts : 
        new_id  = accounts[-1]["id"]+1  
    else : 
        new_id =  1 

    new_account = account.model_dump()
    new_account["id"] = new_id  
    accounts.append(new_account)
    return new_account
'''



""" 
from fastapi import FastAPI   ,HTTPException
from typing import Optional  
from pydantic import BaseModel  

app  = FastAPI()
class CreateBooking(BaseModel ) : 
    guest : str  
    room:int      
    days:int   
    status : str 

bookings = [
    {
        "id": 1,
        "guest": "Ram",
        "room": 101,
        "days": 3,
        "status": "Booked"
    },
    {
        "id": 2,
        "guest": "Sita",
        "room": 102,
        "days": 2,
        "status": "Cancelled"
    },
    {
        "id": 3,
        "guest": "Hari",
        "room": 103,
        "days": 5,
        "status": "Booked"
    }
]


@app.get("/bookings")  
def get_bookings () :    
    if not bookings : 
        raise HTTPException  (  
            status_code= 404  ,  
            detail= "Book not Found "
        )
    return  bookings


@app.get("/bookings/filter")
def get_booking_byQ   (guest:Optional[str] = None , status:Optional[str]  = None)   : 
    filtered_booking  = bookings

    if guest is not None :  
        filtered_booking = [ 
            g for g in filtered_booking   
            if g["guest"].lower()  == guest.lower()
        ]
    if status is not None : 
        filtered_booking = [  
            s for s in filtered_booking   
            if s["status"].lower()  == status.lower()
        ]
    if not filtered_booking  :   
        raise HTTPException  (  
            status_code= 404 , 
            detail= "No booking found"
        )
    return filtered_booking


@app.get("/bookings/{booking_id}")
def get_booking_by_id (booking_id : int)  : 
    for i  in bookings : 
        if i["id"]   == booking_id : 
            return  i    

    raise HTTPException ( 
        status_code=404 , 
        detail= "booking id not Found"
    )

@app.post("/bookings")
def add_bookings (book : CreateBooking) : 
    if book.guest.strip() == "" : 
        raise HTTPException ( 
            status_code=400 , 
            detail="please fill the blank"
        )  

    if book.days <= 0 or book.room  <= 0: 
        raise HTTPException ( 
            status_code=400 , 
            detail= "book day most be positive and greater than 0"
        )

    if book.status != "Booked" and book.status != "Cancelled" : 
        raise  HTTPException ( 
            status_code=400 , 
            detail= "Status must be Booked / Cancelled"
        )

    if bookings  : 
        new_id   = bookings[-1]["id"] +1   
    if not bookings : 
        new_id  = 1   

    new_booking  = book.model_dump()
    new_booking["id"]   = new_id  
    bookings.append(new_booking)
    return new_booking
"""


'''
from fastapi import FastAPI  ,HTTPException 
from pydantic import BaseModel  
from typing import Optional  

app  = FastAPI()
class CreateProduct(BaseModel) : 
    name :str   
    category :str   
    price : float  
    stock :int   


products = [
    {
        "id": 1,
        "name": "Laptop",
        "category": "Electronics",
        "price": 85000,
        "stock": 5
    },
    {
        "id": 2,
        "name": "Mouse",
        "category": "Electronics",
        "price": 1500,
        "stock": 20
    },
    {
        "id": 3,
        "name": "Keyboard",
        "category": "Electronics",
        "price": 3000,
        "stock": 0
    },
    {
        "id": 4,
        "name": "Notebook",
        "category": "Stationery",
        "price": 200,
        "stock": 50
    }
]


@app.get("/products")   
def get_products  ( )  : 
    if not products :  
        raise HTTPException ( 
            status_code=404 ,  
            detail= "Products not found "
        )
    return products


@app.get("/products/filter")
def get_product_by_querry (category :Optional [str] = None , max_price:Optional[float] = None , in_stock : Optional[bool] = None ) : 
    filter_product  = products  

    if category is not None  : 
        filter_product   = [  
            c for c in filter_product   
            if c["category"].lower()  == category.lower()
        ]
    if max_price is not None : 
        filter_product       =  [ 
            p for p  in filter_product   
            if p["price"] <= max_price  
        ]
    if  in_stock is not None : 
        if in_stock :  
            filter_product  = [p for p in filter_product  if p["stock"]  > 0]   
        else  : 
            filter_product = [p for  p in filter_product if p["stock"] == 0 ]  

    if not filter_product : 
        raise HTTPException (  
            status_code= 404 ,  
            detail= "No products matched the filter criteria."
        )
    return filter_product






@app.get("/products/{product_id}")   
def get_products_by_id(product_id :int) : 
    for i  in products : 
        if i["id"]  == product_id  : 
            return i   
    raise HTTPException (  
        status_code= 404 ,  
        detail= f"product id {product_id} not found"
    )


@app.post ("/products")

def post_product (product :CreateProduct) : 
    if product.name.strip () == "" or product.category.strip () == "" : 
        raise HTTPException ( 
            status_code=400 , 
            detail= "Please Do not leave the blank onf name and category ,"
        )
    if product.price <= 0 : 
        raise HTTPException ( 
            status_code=400 , 
            detail= "price must be above 0"

        )

    if product.stock  < 0 : 
        raise HTTPException  ( 
            status_code= 400    , 
            detail= "please ensure thaht stock be positive"
        )
    if products : 
        new_id   = products[-1]["id"]+1 
    else : 
        new_id  = 1   

    new_product  = product.model_dump()
    new_product["id"]  = new_id  
    products.append(new_product)
    return new_product

'''



'''
from typing import Optional
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

inventory = [
    {"id": 101, "title": "Wireless Mouse", "category": "Electronics", "price": 1200.0, "stock": 15, "discount": 10.0},
    {"id": 102, "title": "Mechanical Keyboard", "category": "Electronics", "price": 4500.0, "stock": 0, "discount": 0.0},
    {"id": 103, "title": "Python Programming Book", "category": "Books", "price": 850.0, "stock": 30, "discount": 5.0},
    {"id": 104, "title": "Gaming Monitor", "category": "Electronics", "price": 25000.0, "stock": 4, "discount": 15.0},
]


# 1. Request Body Schema
class ItemCreate(BaseModel):
    title: str = Field(..., min_length=3)
    category: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    discount: float = Field(0.0, ge=0.0, le=50.0)


# 2. Response Schema
class ItemResponse(BaseModel):
    id: int
    title: str
    category: str
    price: float
    final_price: float
    stock: int


# POST Endpoint
@app.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate):
    new_id = max((i["id"] for i in inventory), default=100) + 1
    calculated_final_price = item.price - (item.price * item.discount / 100.0)

    new_item = {
        "id": new_id,
        "title": item.title,
        "category": item.category,
        "price": item.price,
        "final_price": calculated_final_price,
        "stock": item.stock,
        "discount": item.discount
    }
    
    inventory.append(new_item)
    return new_item


# PUT Endpoint
@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: ItemCreate):
    for i in inventory:
        if i["id"] == item_id:
            calculated_final_price = item.price - (item.price * item.discount / 100.0)
            
            i["title"] = item.title
            i["category"] = item.category
            i["price"] = item.price
            i["stock"] = item.stock
            i["discount"] = item.discount
            i["final_price"] = calculated_final_price
            
            return i

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item with ID {item_id} not found"
    )


# DELETE Endpoint
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(inventory):
        if item["id"] == item_id:
            inventory.pop(index)
            return {"message": "Item deleted successfully"}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item with ID {item_id} not found"
    )
'''  




'''IMPORTANT 
from fastapi import FastAPI  ,HTTPException 
from pydantic import BaseModel  
from  typing import Optional  


app  = FastAPI ()

class CreateStudent(BaseModel) : 
    name : str   
    age : int  
    course : str   
    active :bool 

class UpdateStudent(BaseModel) : 
    name : Optional[str]    = None  
    age : Optional[int]  = None  
    course : Optional[str]  = None  
    active : Optional[bool] = None  

students = [
    {
        "id": 1,
        "name": "Ram",
        "age": 20,
        "course": "Python",
        "active": True
    },
    {
        "id": 2,
        "name": "Sita",
        "age": 21,
        "course": "Data Science",
        "active": True
    },
    {
        "id": 3,
        "name": "Hari",
        "age": 19,
        "course": "Python",
        "active": False
    }
]


@app.get("/students")
def get_stuents   () : 
    if not students : 
        raise  HTTPException ( 
            status_code= 404 , 
            detail= "Student not found"
        )
    return  students


@app.get("/students/filter")
def get_student_by_q (course:Optional[str] = None , active:Optional[bool] = None)   : 
    filtered_student  = students  

    if course is not None : 
        filtered_student   = [  
            c for c in filtered_student   
            if c["course"].lower()  == course.lower()
        ]
    if active is not None : 
        filtered_student  = [ 
            a for a in filtered_student  
            if a["active"]  == active 
        ]

    if not filtered_student : 
        raise HTTPException ( 
            status_code=404 ,  
            detail= " no student found"
        )
    return filtered_student

@app.get("/students/{student_id}")
def get_student_by_id (student_id :int) : 
    for   student in students :  
        if student["id"]  == student_id : 
            return student  
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"student  with id {student_id} not found"
    )

@app.post("/students")
def post_student (student : CreateStudent ,) : 
    if student.name.strip()  == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please fill the name"
        )

    if student.age <= 0 : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Please ensure that the age is most be greater than 0"
        )   

    if students : 
        new_id  = students[-1]["id"]+1  
    else :
        new_id  = 1   

    new_student  = student.model_dump()
    new_student["id"]  = new_id  
    students.append(new_student)
    return new_student

@app.put("/students/{student_id}")
def change_data(student_id: int, student_details: CreateStudent):
    if student_details.name.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the  name must be not whitespace"
        )  

    if  student_details.age <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail   = "age must be positive and above the 0"
        )
    
    for index,student  in enumerate (students) : 
        if student["id"]   == student_id : 
            change_detail   = student_details.model_dump()
            change_detail["id"]  = student_id  
            students[index]  = change_detail  
            return  change_detail

    raise HTTPException(
        status_code=404,
        detail=f"student with ID {student_id} not found"
    )

    

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            del students[index]
            return {"message": f"student with ID {student_id} deleted"}

    raise HTTPException(
        status_code=404,
        detail=f"student with ID {student_id} not found"
    )


@app.patch("/students/{student_id}")
def update_student_partial(student_id: int, student_updates: UpdateStudent):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            updated_student = student.copy()

            if student_updates.name is not None:
                if student_updates.name.strip() == "":
                    raise HTTPException(
                        status_code=400,
                        detail="Ensure that the name must not be whitespace"
                    )
                updated_student["name"] = student_updates.name

            if student_updates.age is not None:
                if student_updates.age <= 0:
                    raise HTTPException(
                        status_code=400,
                        detail="age must be positive and above 0"
                    )
                updated_student["age"] = student_updates.age

            if student_updates.course is not None:
                updated_student["course"] = student_updates.course

            if student_updates.active is not None:
                updated_student["active"] = student_updates.active

            students[index] = updated_student
            return updated_student

    raise HTTPException(
        status_code=404,
        detail=f"student with ID {student_id} not found"
    )
'''



'''
from fastapi import FastAPI    , HTTPException
from typing import Optional  
from pydantic import BaseModel  

app  = FastAPI ()

class CreateEmployee(BaseModel) : 
    name : str  
    department:str  
    salary :  float  
    active: bool 


class EmployeeUpdate(BaseModel) : 
    name  : Optional[str] = None  
    department : Optional[str] = None  
    salary : Optional[float]  = None  
    active : Optional[bool] = None


employees = [
    {
        "id": 1,
        "name": "Ram",
        "department": "IT",
        "salary": 50000,
        "active": True
    },
    {
        "id": 2,
        "name": "Sita",
        "department": "HR",
        "salary": 45000,
        "active": True
    },
    {
        "id": 3,
        "name": "Hari",
        "department": "IT",
        "salary": 60000,
        "active": False
    }
]


@app.get("/employees")
def get_employee  () : 
    if not employees :   
        HTTPException ( 
            status_code= 404,  
            detail="Employees Not found"
        )
    return employees  



@app.get("/employees/filter")
def get_employee_by_querry (department:Optional[str]  = None , active : Optional[bool]  = None)  :    
    filtered_employees = employees    

    if department is not None : 
        filtered_employees  = [ 
            d for d in filtered_employees   
            if d["department"].lower()  == department.lower()
        ]   
    if active is not None : 
        filtered_employees  = [  
            a for a in filtered_employees  
            if a["active"] == active
        ]    

    if not filtered_employees : 
        raise  HTTPException (  
            status_code= 404 , 
            detail= " Student not Found"
        )
    return filtered_employees


@app.get("/employees/{employee_id}")
def get_employee_by_id (employee_id :int) : 
    for emp in employees   : 
        if emp["id"]  == employee_id : 
            return emp  
        
    raise  HTTPException ( 
        status_code= 404 ,  
        detail= f"With id {employee_id} not found"
    )


@app.post ("/employees")
def create_employee (detail : CreateEmployee) : 
    if detail.name.strip()  == ""  or detail.department.strip()  == "": 
        raise HTTPException ( 
            status_code= 400 ,  
            detail = "Donot leave the blank on name or department" , 
            
        )

    if detail.salary <= 0 : 
        raise HTTPException (  
            status_code=400 , 
            detail="Salary most be positive and above  0 "
        )

    if employees : 
        new_id  = employees[-1]["id"] +1   
    else : 
        new_id  = 1   

    new_employee = detail.model_dump()  
    new_employee["id"]   = new_id  
    employees.append(new_employee)
    return  new_employee 



@app.put("/employees/{employee_id}")   
def change_data (employee_id :int  , detail  : CreateEmployee) : 

    for index,emp in enumerate(employees) : 
        if emp["id"]  == employee_id : 
            change   = detail.model_dump()
            change["id"]   = employee_id   
            employees[index]   =  change  
            return change    

    raise  HTTPException ( 
        status_code= 404 ,  
        detail= f"with id {employee_id} not found"
    )


@app.delete("/employees/{employee_id}")
def delete_employee (employee_id  : int)  :  
    for   index, emp in enumerate (employees) : 
        if emp["id"]   == employee_id : 
            del employees[index]
            return  {
                "message" : f"employee id {employee_id} information delete "  , 
                "details" : emp
            }
    raise HTTPException (  
        status_code= 404 , 
        detail= f"with id {employee_id } not found"
    )


@app.patch("/employees/{employee_id}")
def update_data (employee_id : int  , data : EmployeeUpdate) : 
    for emp  in employees : 
        if emp["id"]   == employee_id  : 
            stored_data  = data.model_dump(exclude_unset=True)   
            emp.update(stored_data)
            return {"message": "Employee updated successfully", "employee": emp}
    raise HTTPException (
        status_code=404 , 
        detail= "employee not found"
    )
'''




'''
from fastapi import FastAPI  ,HTTPException
from typing import Optional  
from pydantic  import BaseModel  

app  = FastAPI()  

class CreateOrders(BaseModel) : 
    customer : str  
    item : str
    category : str  
    quantity : int   
    price : float  
    status  : str  

class Change(BaseModel) : 
    customer :Optional[str] =None  
    item:Optional[str] = None  
    category :Optional[str] = None 
    quantity : Optional[int] = None  
    price : Optional[float] = None  
    status  : Optional[str] = None

orders = [
    {
        "id": 1,
        "customer": "Amit",
        "item": "Pizza",
        "category": "Fast Food",
        "quantity": 2,
        "price": 1200,
        "status": "Preparing"
    },
    {
        "id": 2,
        "customer": "Nisha",
        "item": "Momo",
        "category": "Snacks",
        "quantity": 3,
        "price": 450,
        "status": "Delivered"
    },
    {
        "id": 3,
        "customer": "Bikash",
        "item": "Burger",
        "category": "Fast Food",
        "quantity": 1,
        "price": 350,
        "status": "Pending"
    },
    {
        "id": 4,
        "customer": "Riya",
        "item": "Chowmein",
        "category": "Chinese",
        "quantity": 2,
        "price": 500,
        "status": "Preparing"
    }
]


@app.get("/orders")
def get_orders () : 
    if not orders : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Orders Not found"
        )
    return orders


@app.get("/orders/filter")
def get_order_by_filter(customer :Optional[str] =None , category:Optional[str] = None , status:Optional[str] = None) : 
    filtered_orders = orders  

    if customer is not None : 
        filtered_orders = [ 
            c  for c in filtered_orders  
            if c["customer"].lower()  == customer.lower()
        ]

    if category is not None : 
        filtered_orders  =[ 
            c for c in filtered_orders   
            if c["category"].lower()  == category.lower()
        ]

    if status is not None : 
        filtered_orders  = [ 
            s for s in filtered_orders  
            if s["status"].lower()  == status.lower()
        ]  

    if not filtered_orders : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "orders not found"
        )
    return filtered_orders




@app.get("/orders/{order_id}")
def get_orders_by_id (order_id :int)  : 
    for order in orders : 
        if order["id"]  == order_id : 
            return order
        
    raise HTTPException ( 
        status_code=404 , 
        detail= f"with orders id {order_id} not found"
    )


@app.post ("/orders")
def post (create: CreateOrders) : 
    if create.customer.strip() == "" : 
        raise HTTPException ( 
            status_code=400 , 
            detail="please fill the customer"
        )
    if create.item.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please fill the item"
        )
    if create.quantity <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please insure that quantity must be above 0"
        )  

    if create.price <=0  : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please insure that quantity must be above 0"
        )

    if create.status not in ["pending","preparing","delivered"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Only fill the pending/preparing and delivered"
        )

    if orders : 
        new_id  = orders[-1]["id"]+1  
    else : 
        new_id = 1   

    new_orders  = create.model_dump()
    new_orders["id"]  = new_id  
    orders.append(new_orders)
    return new_orders


@app.put("/orders/{order_id}")  
def put (order_id :int , all_change: CreateOrders) : 
    for index,order in enumerate(orders) : 
        if order["id"] == order_id : 
            change  = all_change.model_dump()
            change["id"]    = order_id   
            orders[index]  = change  
            return change  

    raise HTTPException ( 
        status_code= 404 ,  
        detail= f"with id {order_id} not found"
    )


@app.patch ("/orders/{order_id}")
def patch (order_id :int ,  update:Change) : 
    for order in orders : 
        if order["id"] == order_id : 
            update_data = update.model_dump(exclude_unset=True)
            order.update(update_data)
            return update_data  
    raise HTTPException ( 
        status_code= 404 , 
        detail=f"with id {order_id} not found"
    )

@app.delete("/orders/{order_id}")
def delete (order_id : int)  : 
    for index,order  in enumerate(orders) : 
        if order["id"]  == order_id : 
            del orders[index]    
            return { 
                "message" :f"id with {order_id} orders delete"
            }
    raise HTTPException( 
        status_code= 404 , 
        detail= "not found"
    )
'''



''' 
from fastapi import FastAPI  ,HTTPException
from typing import Optional  
from pydantic import BaseModel  


app =  FastAPI()

class CreateRental(BaseModel) : 
    customer:str
    vehicle:str
    vehicle_type:str
    days:int
    daily_rate:float
    returned:bool

class UpdateRental(BaseModel) : 
    customer : Optional[str]  
    vehicle : Optional[str]
    vehicle_type : Optional[str]
    days :Optional[int]
    daily_rate: Optional[float]
    returned:Optional[bool]


rentals = [
    {
        "id": 1,
        "customer": "Anil",
        "vehicle": "Toyota Corolla",
        "vehicle_type": "Car",
        "days": 4,
        "daily_rate": 2500,
        "returned": False
    },
    {
        "id": 2,
        "customer": "Mina",
        "vehicle": "Honda Dio",
        "vehicle_type": "Bike",
        "days": 2,
        "daily_rate": 800,
        "returned": True
    },
    {
        "id": 3,
        "customer": "Kiran",
        "vehicle": "Mahindra Scorpio",
        "vehicle_type": "SUV",
        "days": 6,
        "daily_rate": 4000,
        "returned": False
    },
    {
        "id": 4,
        "customer": "Puja",
        "vehicle": "Yamaha FZ",
        "vehicle_type": "Bike",
        "days": 3,
        "daily_rate": 1200,
        "returned": False
    }
]


@app.get("/rentals")
def get_rentals () : 
    if not rentals :   
        raise HTTPException ( 
            status_code= 404 ,  
            detail= "rentals not found"
        )
    return rentals 


@app.get("/rentals/filter")
def get_rental_by_querry (customer:Optional[str] = None , vehicle_type:Optional[str] = None, returned:Optional[bool] = None) :
    filtered_rental = rentals  
    if customer is not None : 
        filtered_rental  = [ 
            c for c in  filtered_rental  
            if c["customer"].lower()  == customer.lower()
        ]

    if vehicle_type is not None : 
        filtered_rental  = [ 
            v for v in filtered_rental  
            if v["vehicle_type"].lower()  == vehicle_type.lower()
        ]

    if returned is not None : 
        filtered_rental   = [ 
            r for r in filtered_rental  
            if r["returned"]  == returned
        ]
    if not filtered_rental : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Not filtered rentals"
        )

    return filtered_rental




@app.get("/rentals/{rental_id}")
def get_rental_by_id(rental_id :int) : 
    for rental in rentals : 
        if rental["id"] ==rental_id : 
            return rental    
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With ID {rental_id} not found"
    )

@app.post("/rentals")
def create_rentals(create :CreateRental) : 
    if create.customer.strip()  =="" : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Please fill the customer option"
        )

    if create.vehicle.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Please fill the vehicle option"
        )

    if create.days <= 0 : 
        raise HTTPException ( 
            status_code= 400   , 
            detail="Please days must be above then 0"
        )
    if create.daily_rate <=0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Ensure that the daily rate be above 0"
        )
    if create.vehicle_type not in ["Car","Bike","Suv"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Vehicle type must be Car/Bike/Suv"
        )

    if rentals : 
        new_id = rentals[-1]["id"]+1  
    else : 
        new_id = 1  

    new_rental  = create.model_dump()
    new_rental["id"] = new_id  
    rentals.append(new_rental)
    return new_rental


@app.put("/rentals/{rental_id}")  
def put (rental_id :int, create:CreateRental) : 
    for index,rental in enumerate(rentals) : 
       if rental["id"]  == rental_id : 
           change  = create.model_dump()
           change["id"]  = rental_id 
           rentals[index]  = change  
           return change  
    raise HTTPException ( 
        status_code= 404 , 
        detail=f"With ID {rental_id} not found"
    )


@app.patch("/rentals/{rental_id}")
def patch (rental_id :int , update:UpdateRental): 
    if update.days is not None and update.days <= 0 : 
        raise HTTPException ( 
            status_code=400 , 
            detail="make sure that day must be above 0"
        )

    if update.daily_rate is not None and update.daily_rate <=0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="make sure that daily rate must be above 0"
        )

    if update.vehicle_type is not None and update.vehicle_type not in ["Car","Bike","Suv"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "vehicle type most be Car/Bike/Suv"
        )
    
    for index,rental in enumerate(rentals) : 
        if rental["id"]  == rental_id : 
            updates  = update.model_dump(exclude_unset=True)
            # rental.update(updates)
            # return updates
            updates["id"]  = rental_id  
            rentals[index].update(updates)
            return rentals[index]
    raise HTTPException ( 
        status_code= 404 , 
        detail=f"With ID {rental_id} not found"
    )

    
@app.delete("/rentals/{rental_id}")
def delete (rental_id :int) : 
    for index,rental in enumerate(rentals) : 
        if rental["id"] == rental_id : 
            del rentals[index]  
            return { 
                "message" : f"with id {rental_id} delete" ,
                "details" : rental
            }
    raise HTTPException ( 
        status_code=404 , 
        detail=f"with id {rental_id} not found"
    )
'''


'''
from fastapi import FastAPI  ,HTTPException  
from typing import Optional  
from pydantic import BaseModel  

app = FastAPI()
class CreateRepairs (BaseModel) : 
    customer : str    
    device : str  
    issue : str  
    repair_cost  : float   
    status : str   
    paid: bool

class UpdateRepairs(BaseModel) : 
    customer : Optional[str] = None  
    device : Optional[str] = None  
    issue  : Optional[str] = None  
    repair_cost : Optional[float] = None  
    status :Optional[str] = None  
    paid : Optional[bool] = None  

repairs = [
    {
        "id": 1,
        "customer": "Aayush",
        "device": "iPhone 13",
        "issue": "Screen damaged",
        "repair_cost": 12000,
        "status": "Pending",
        "paid": False
    },
    {
        "id": 2,
        "customer": "Nisha",
        "device": "Samsung S23",
        "issue": "Battery problem",
        "repair_cost": 6500,
        "status": "Completed",
        "paid": True
    },
    {
        "id": 3,
        "customer": "Rohan",
        "device": "Redmi Note 12",
        "issue": "Charging problem",
        "repair_cost": 3000,
        "status": "Repairing",
        "paid": False
    },
    {
        "id": 4,
        "customer": "Sabina",
        "device": "OnePlus 11",
        "issue": "Camera problem",
        "repair_cost": 8000,
        "status": "Completed",
        "paid": True
    }
]


@app.get("/repairs")
def get_repairs () : 
    if not repairs  : 
        raise HTTPException ( 
            status_code= 404 , 
            detail="repairs not found"
        )

    return repairs  

@app.get("/repairs/filter")
def get_by_filter (customer : Optional[str] = None , status:Optional[str] = None , paid:Optional[bool] = None) : 
    filtered_repairs  = repairs  

    if customer is not None : 
        filtered_repairs   = [  
            c for c in filtered_repairs  
            if c["customer"].lower()  == customer.lower()
        ]  

    if status is not None : 
        filtered_repairs   = [  
            s for s in filtered_repairs   
            if s["status"].lower()   == status.lower()
        ]
    if paid is not None : 
        filtered_repairs  = [ 
            p for p in filtered_repairs  
            if p["paid"]  == paid
        ]
    if not filtered_repairs : 
        raise HTTPException  ( 
            status_code= 404 ,  
            detail= "Repairs not found"
        )

    return filtered_repairs  

@app.get("/repairs/{repair_id}")   
def get_by_id (repair_id : int) : 
    for repair  in repairs : 
        if repair["id"]  == repair_id : 
            return repair  
    raise HTTPException ( 
        status_code= 404 ,  
        detail= f"With id {repair_id} not found"
    )


@app.post("/repairs")
def post(create : CreateRepairs):  
    if create.customer.strip() == "" : 
        raise HTTPException ( 
            status_code= 400   , 
            detail= "please donot leave the customer blank"
        )
    if create.device.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please don't leave the device blank"
        )

    if create.issue.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that issue dont be blank"
        )

    if create.repair_cost <=0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Insure that the repair cost above 0"
        )

    if create.status not in ["Pending","Repairing","Completed"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please status only be Pending/Repairing/Completed only"
        )

    if repairs : 
        new_id  = repairs[-1]["id"]+1   
    else : 
        new_id  = 1  

    create_new  = create.model_dump()
    create_new["id"]  = new_id  
    repairs.append(create_new)
    return create_new


@app.put("/repairs/{repair_id}")
def put (repair_id : int , create: CreateRepairs) : 
    for  index,repair in enumerate(repairs) : 
        if repair["id"]  == repair_id : 
            change= create.model_dump()
            change["id"]  = repair_id  
            repairs[index] = change 
            return change 

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {repair_id} not found"
    )

@app.patch("/repairs/{repair_id}")
def patch (repair_id : int , allupdate: UpdateRepairs) : 
    if allupdate.repair_cost is not None and allupdate.repair_cost <=0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="repair cost must be above 0"
        )

    if allupdate.status is not  None and allupdate.status not in ["Pending","Repairing","Completed"] :  
        raise HTTPException ( 
            status_code= 400 , 
            detail= "status must be Pending/Repairing/Completed"
        )

    
    for index,repair in enumerate(repairs) : 
        if repair["id"]  == repair_id  :  
            update = allupdate.model_dump(exclude_unset=True)
            update["id"] = repair_id
            repairs[index].update(update)
            return repairs[index]
    raise HTTPException ( 
        status_code= 404  , 
        detail= f"With id {repair_id} not found"
    )

@app.delete("/repairs/{repair_id}")
def delete (repair_id : int) :  
    for index,rep  in enumerate (repairs ): 
        if rep["id"]  == repair_id : 
            del  repairs[index]
            return { 
                "message" : f"with id {repair_id} deleted"  , 
                "Details" : rep
            }
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"with id {repair_id} not found"
    )
'''




'''
from fastapi import FastAPI  ,HTTPException  
from typing import Optional  
from pydantic import BaseModel 

app   = FastAPI()

class CreateTicket (BaseModel) : 
    passenger : str   
    route : str  
    seat_no  : int
    fare : float   
    travel_date : str
    confirmed : bool   

class ChangeTicket(BaseModel) : 
    passenger : Optional[str] = None  
    route : Optional[str] = None  
    seat_no  : Optional[int] = None  
    fare : Optional[float] = None  
    travel_date  : Optional[str] = None  
    confirmed : Optional[bool] = None  

tickets = [
    {
        "id": 1,
        "passenger": "Bikash",
        "route": "Kathmandu-Pokhara",
        "seat_no": 12,
        "travel_date": "2026-09-20",
        "fare": 1200,
        "confirmed": True
    },
    {
        "id": 2,
        "passenger": "Suman",
        "route": "Butwal-Kathmandu",
        "seat_no": 7,
        "travel_date": "2026-09-21",
        "fare": 1500,
        "confirmed": False
    },
    {
        "id": 3,
        "passenger": "Rita",
        "route": "Pokhara-Chitwan",
        "seat_no": 18,
        "travel_date": "2026-09-22",
        "fare": 900,
        "confirmed": True
    },
    {
        "id": 4,
        "passenger": "Nabin",
        "route": "Kathmandu-Biratnagar",
        "seat_no": 25,
        "travel_date": "2026-09-23",
        "fare": 1800,
        "confirmed": True
    }
]


@app.get("/tickets")
def get_tickets () ->  object : 
    if not tickets  : 
        raise HTTPException (  
            status_code= 404     , 
            detail= "Tickets not found"
        )
    return tickets


@app.get("/tickets/filter")
def get_filter_ticket (route: Optional[str] = None , confirmed : Optional[bool] = None , passenger :Optional[str] = None) : 
    filtered_tickets  = tickets  

    if route is not None :  
        filtered_tickets  = [ 
            r for r  in filtered_tickets  
            if r["route"].lower()  == route.lower()
        ]

    if confirmed is not None :  
        filtered_tickets  = [  
            c for c in filtered_tickets    
            if c["confirmed"]  == confirmed  
        ]  

    if passenger is not None : 
        filtered_tickets  = [ 
            p for p in filtered_tickets  
            if p["passenger"].lower()  == passenger.lower()
        ]
    if not filtered_tickets : 
        raise HTTPException  ( 
            status_code= 404 , 
            detail= "NOT Filtered Ticket found"
        )
    return filtered_tickets 


@app.get("/tickets/{ticket_id}")
def get_ticket_by_id (ticket_id : int) : 
    for  ticket in tickets : 
        if ticket["id"]  == ticket_id : 
            return ticket  

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {ticket_id} not found"
    )

@app.post("/tickets")
def post_ticket (new: CreateTicket) :  
    if new.passenger.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please dont leave blank on passenger"
        )   
    if new.route.strip() == ""  : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Please dont leave blank on Route"
        )

    if new.seat_no <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Seat no most be above 0"
        )   

    if new.fare < 100  : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "fare price most be above  100"
        )
    if new.travel_date.strip () ==""  :  
        raise  HTTPException ( 
            status_code= 400 , 
            detail= "Please dont leave the travel date blank"
        )  

    if tickets : 
        new_id  = tickets[-1]["id"] + 1   
    else : 
        new_id  = 1   

    new_ticket  = new.model_dump()
    new_ticket["id"]  = new_id  
    tickets.append(new_ticket)
    return new_ticket 


@app.put("/tickets/{ticket_id}")
def put_ticket (ticket_id :int , replace : CreateTicket) :    
    for index, ticket  in enumerate(tickets) : 
        if ticket["id"]  ==  ticket_id : 
            update =  replace.model_dump()
            update["id"] = ticket_id   
            tickets[index]  = update  
            return update  
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {ticket_id} not found"
    )


@app.patch("/tickets/{ticket_id}")
def patch_ticket     (ticket_id : int , change : ChangeTicket) :    

    if change.seat_no is not None and  change.seat_no <=0  : 
        raise HTTPException ( 
            status_code= 400 ,  
            detail= "Seat_no must be above  0"
        )

    if change.fare is not None and  change.fare < 100 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please enusure that ticket fare be over 100"
        )

    if change.passenger is not None and change.passenger.strip() == "" : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Ensure that passenget not leave blank"
        )  
    if change.route is not None and change.route.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that Route not be Blank"
        )  
    if change.travel_date is not None and change.travel_date.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 ,  
            detail= "Ensure that travel date is not blank"
        )
    
    for index,ticket in enumerate(tickets) : 
        if ticket["id"] == ticket_id : 
            update_data = change.model_dump(exclude_unset= True)
            update_data["id"]  = ticket_id         
            tickets[index].update(update_data)  
            return tickets[index]    
        
    raise HTTPException ( 
        status_code= 404 ,    
        detail= f"With ID {ticket_id} not found " 
    )

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id : int) : 
    for index, ticket in enumerate(tickets) : 
        if ticket["id"] == ticket_id : 
            del tickets[index]
            return {
                "message" : f"id {ticket_id} is deleted" , 
                "details" : ticket
            } 
            
    raise HTTPException ( 
        status_code= 404 ,  
        detail= f"With id {ticket_id} not found"
    )
'''



'''
from fastapi import FastAPI  ,HTTPException
from pydantic import BaseModel


app = FastAPI()


class CreateParcels (BaseModel) : 
    sender:str  
    receiver : str  
    destination : str  
    weight : float  
    delivery_fee : float 
    status :str  
    cod : bool


class ChangeParcels (BaseModel) : 
    sender : str | None = None 
    receiver :str | None= None  
    destination  :str | None = None  
    weight  :float | None = None  
    delivery_fee : float  |None = None  
    status :str | None = None  
    cod : bool  | None = None  



parcels = [
    {
        "id": 1,
        "sender": "Arjun",
        "receiver": "Mina",
        "destination": "Pokhara",
        "weight": 2.5,
        "delivery_fee": 450,
        "status": "In Transit",
        "cod": False
    },
    {
        "id": 2,
        "sender": "Ramesh",
        "receiver": "Sita",
        "destination": "Butwal",
        "weight": 5.0,
        "delivery_fee": 800,
        "status": "Delivered",
        "cod": True
    },
    {
        "id": 3,
        "sender": "Kiran",
        "receiver": "Bikash",
        "destination": "Chitwan",
        "weight": 1.2,
        "delivery_fee": 300,
        "status": "Pending",
        "cod": True
    },
    {
        "id": 4,
        "sender": "Nisha",
        "receiver": "Aayush",
        "destination": "Dharan",
        "weight": 3.8,
        "delivery_fee": 600,
        "status": "In Transit",
        "cod": False
    }
]



@app.get("/parcels")
def get_parcels () : 
    if not parcels : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Parcels Not Found"
        )
    return parcels



@app.get("/parcels/filter")
def get_parcels_by_filter (destination : str | None = None  , status:str | None = None , cod : bool |None=None) : 
    filtered_parcels   = parcels   

    if destination is not None : 
        filtered_parcels = [  
            d for d in filtered_parcels  
            if d["destination"].lower() == destination.lower()
        ]

    if status is not None : 
        filtered_parcels = [ 
            s for  s in filtered_parcels  
            if s["status"].lower() == status.lower()
        ]

    if cod is not None : 
        filtered_parcels = [ 
            c for c in filtered_parcels  
            if c["cod"]== cod
        ]
    if not filtered_parcels : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Not Found Parcel"
        )
    return filtered_parcels



@app.get("/parcels/{parcel_id}")  
def get_parcel_by_id (parcel_id :int) : 
    for parcel in parcels : 
        if parcel["id"]  == parcel_id : 
            return parcel   
        
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {parcel_id} not found"
    )


@app.post("/parcels")
def post_parcels (create: CreateParcels) : 
    if create.sender.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please ensure that the sender name not be blank"
        )
    if create.receiver.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that the receiver name not blank"
        )
    if create.destination.strip () == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="please ensure that the destination not be blank"
        )

    if create.weight <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "The weight must be above 0"
        )

    if create.delivery_fee <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="the delivey fee must be above 0"
        )  

    if create.status not in  ["Pending","In Transit","Delivered"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that the status only be Pending/In Transit/Delivered"  
        )

    if parcels : 
        new_id = parcels[-1]["id"]+1   
    else : 
        new_id  = 1   

    new_parcel  =  create.model_dump()
    new_parcel["id"]  = new_id  
    parcels.append (new_parcel)
    return new_parcel  



@app.put("/parcels/{parcel_id}")
def put_parcels (parcel_id : int  ,update: CreateParcels) : 
    for index,par  in enumerate(parcels) : 
        if par["id"] ==  parcel_id :   
            update_parcel  = update.model_dump()
            update_parcel["id"] =  parcel_id   
            parcels[index] = update_parcel  
            return update_parcel  
    raise HTTPException ( 
        status_code= 400  , 
        detail= f"With id {parcel_id} not found "
    )


@app.patch("/parcels/{parcel_id}")
def patch_data (parcel_id :int , change : ChangeParcels) : 

    if change.weight is not None and change.weight <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Weight must be above 0"
        )

    if change.delivery_fee is not None and  change.delivery_fee <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "delivery fee must be above 0"
        )

    if change.sender is not None and change.sender.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that sender not be blank"
        )  
    if change.receiver is not None and change.receiver.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that receiver not be blank"
        )  

    if change.destination is not None and change.destination.strip () == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure that destination not be blank"
        )    

    if change.status is not None and change.status not in ["Pending","In Transit","Delivered"]  : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Please fill status with Pending/In Transit/Delivered"
        )
    for index , par  in enumerate(parcels)  : 
        if par["id"] == parcel_id : 
            change_data  = change.model_dump(exclude_unset=True)
            change_data["id"]  = parcel_id  
            parcels[index].update(change_data)
            return change_data  
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"with id {parcel_id} not found"
    )


@app.delete("/parcels/{parcel_id}")
def delete_parcels (parcel_id:int) : 
    for index,par in enumerate(parcels) : 
        if par["id"] == parcel_id : 
            del parcels[index]
            return { 
                "message" : f"With id {parcel_id} deleted" , 
                "details" : par
            }
    raise HTTPException ( 
        status_code= 404 ,  
        detail= f"With id {parcel_id} not found"
    )
'''



'''
from  fastapi import FastAPI , HTTPException
from pydantic import BaseModel  

app  = FastAPI()


class CreateShows(BaseModel) : 
    movie: str   
    hall : str  
    show_time : str  
    ticket_price : float  
    available_seat : int  
    is_3d : bool

class ChangeShows(BaseModel) : 
    movie : str | None = None  
    hall : str | None = None   
    show_time : str | None = None  
    ticket_price : float  | None = None  
    available_seat : int | None = None 
    is_3d : bool  | None= None  

shows = [
    {
        "id": 1,
        "movie": "Interstellar",
        "hall": "Hall A",
        "show_time": "10:30",
        "ticket_price": 350,
        "available_seats": 45,
        "is_3d": False
    },
    {
        "id": 2,
        "movie": "Avatar",
        "hall": "Hall B",
        "show_time": "14:00",
        "ticket_price": 500,
        "available_seats": 20,
        "is_3d": True
    },
    {
        "id": 3,
        "movie": "Inception",
        "hall": "Hall C",
        "show_time": "18:30",
        "ticket_price": 400,
        "available_seats": 8,
        "is_3d": False
    },
    {
        "id": 4,
        "movie": "Dune",
        "hall": "Hall A",
        "show_time": "21:00",
        "ticket_price": 550,
        "available_seats": 0,
        "is_3d": True
    }
]



@app.get("/shows")
def get_shows () :  
    if not shows : 
        raise  HTTPException ( 
            status_code=404 , 
            detail= "Shows not found"
        )
    return shows

@app.get("/shows/filter")
def get_show_by_querry (movie : str | None= None  , hall:str| None= None , is_3d : bool | None = None) : 
    filtered_shows  = shows   

    if movie is not None : 
        filtered_shows   = [ 
            m for m in filtered_shows   
            if m["movie"].lower()  == movie.lower()
        ]

    if hall is not None : 
        filtered_shows = [  
            h for h in filtered_shows  
            if h["hall"].lower()  == hall.lower()
        ]
    if is_3d is not None : 
        filtered_shows  = [  
            d for d in filtered_shows  
            if d["is_3d"]  == is_3d
        ]

    if not filtered_shows : 
        raise HTTPException  ( 
            status_code= 404 , 
            detail= "Filteres show not Found"
        )

    return filtered_shows


@app.get("/shows/{show_id}")
def get_shows_by_para (show_id : int)  :  
    for show in shows : 
        if show["id"]  == show_id : 
            return show  

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {show_id} not found"
    )

@app.post("/shows")
def create_shows (create: CreateShows) : 
    if create.movie.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please ensure that movie option is not blank"
        )

    if create.hall.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please ensure that hall option is not blank"
        )

    if create.show_time.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Please ensure that show_time option is not blank"
        )

    if create.ticket_price <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the ticket_price must be above the 0"
        )

    if create.available_seat  < 0 : 
        raise HTTPException ( 
            status_code=400  , 
            detail= "Ensure that the available_seat most be positive"
        )

    if shows : 
        new_id = shows[-1]["id"]+1  
    else : 
        new_id = 1      

    new_show = create.model_dump()
    new_show["id"] = new_id  
    shows.append(new_show) 
    return new_show  

@app.put("/shows/{show_id}")
def put_shows (show_id : int , update: CreateShows) : 
    for index,show in enumerate( shows ) : 
        if show["id"] == show_id : 
            update_shows = update.model_dump()
            update_shows["id"]  = show_id     
            shows[index] = update_shows 
            return update_shows  
    raise HTTPException ( 
        status_code= 404  , 
        detail= f"with id {show_id} not found"
    )


@app.patch("/shows/{show_id}")
def patch_shows (show_id :int , change : ChangeShows) : 

    for show in shows : 
        if show["id"] == show_id : 
            break  
    else : 
        raise HTTPException ( 
                status_code=404 , 
                detail= f"With id {show_id} not found"
            )
    if change.movie is not None  and change.movie.strip()=="" : 
        raise HTTPException ( 
                    status_code= 400 , 
                    detail= "Ensure that the movie/hall/show_time not be blank"
                ) 

    if change.hall is not None and change.hall.strip() == "" : 
        raise HTTPException ( 
                    status_code= 400 , 
                    detail= "Ensure that the movie/hall/show_time not be blank"
                )
    if change.show_time is not None and change.show_time.strip() == "" : 
        raise HTTPException ( 
                    status_code= 400 , 
                    detail= "Ensure that the movie/hall/show_time not be blank"
                )
    if change.ticket_price is not None and change.ticket_price <= 0 : 
        raise HTTPException ( 
            status_code=400    , 
            detail= "Please ensure that ticket_price must be above 0"
        )
    if change.available_seat is not None and  change.available_seat < 0 : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Ensure that the available seat is must be positive"
        )

    for index , show in enumerate(shows)  : 
        if show["id"] == show_id : 
            change_show  = change.model_dump(exclude_unset=True)
            shows[index].update(change_show)
            return shows[index]
        
    


@app.delete("/shows/{show_id}")
def delete_show(show_id : int) : 
    for index, show in enumerate(shows) : 
        if show["id"]  == show_id : 
            del shows[index]
            return { 
                "Message" :f"With id {show_id} found" , 
                "Detail" : show
            }
    raise HTTPException ( 
        status_code=  404 , 
        detail= f"with id {show_id} not found"
    )
'''




''' 
from fastapi import FastAPI , HTTPException  
from pydantic import BaseModel
app  = FastAPI()


class PostMembers (BaseModel): 
    name : str  
    plan : str  
    duration : int 
    fee : float  
    trainer : str  
    active : bool

class PatchMembers(BaseModel) : 
    name : str | None = None  
    plan : str | None = None  
    duration : int | None = None  
    fee : float | None = None  
    trainer : str | None = None  
    active : bool | None = None

members = [
    {
        "id": 1,
        "name": "Aashish",
        "plan": "Monthly",
        "duration": 1,
        "fee": 2500,
        "trainer": "Rahul",
        "active": True
    },
    {
        "id": 2,
        "name": "Sneha",
        "plan": "Quarterly",
        "duration": 3,
        "fee": 6500,
        "trainer": "Priya",
        "active": True
    },
    {
        "id": 3,
        "name": "Roshan",
        "plan": "Yearly",
        "duration": 12,
        "fee": 22000,
        "trainer": "None",
        "active": False
    },
    {
        "id": 4,
        "name": "Kabita",
        "plan": "Monthly",
        "duration": 1,
        "fee": 2500,
        "trainer": "Suman",
        "active": True
    }
]

@app.get("/members") 
def get_members () : 
    if not members : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Members not found"
        )
    return members 


@app.get("/members/filter")
def get_members_by_querry (plan : str | None = None , trainer : str |None = None , active : bool | None =None) : 
    filtered_members  = members  

    if plan is not None : 
        filtered_members  = [ 
            p for p in filtered_members 
            if p["plan"].lower()  == plan.lower()
        ]
    if trainer is not None : 
        filtered_members = [
            t for t in filtered_members  
            if t["trainer"].lower() == trainer.lower()
        ]
    if active is not None : 
        filtered_members = [
            a for a in filtered_members  
            if a["active"] == active 
        ]

    if not filtered_members : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Filtered members not found"
        )

    return filtered_members 


@app.get("/members/{member_id}")
def get_member_by_id  (member_id :int) : 
    for member in members : 
        if member["id"] == member_id : 
            return member  
    raise HTTPException ( 
        status_code= 404 , 
        detail= f"With id {member_id} not found"
    )


@app.post("/members")
def post_members (Create : PostMembers) : 
    if Create.name.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Ensure that the name does not be blank"
        )

    if Create.plan not in ["Monthly", "Quarterly", "Yearly"] : 
        raise HTTPException ( 
            status_code= 400, 
            detail= "Ensure that plan must be Monthly ,Quarterly and Yearly"
        ) 

    if Create.duration <= 0  : 
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Ensure  the duration must be above 0"
        )  
    if Create.fee <=0 : 
        raise HTTPException ( 
            status_code=400 , 
            detail="Ensure the fee must be above 0"
        )

    if Create.trainer.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the  trainer does not be blank"
        )   

    if members : 
        new_id  = members[-1]["id"]+1  
    else : 
        new_id  = 1    

    create_member = Create.model_dump()
    create_member["id"]  = new_id  
    members.append(create_member)
    return create_member


@app.put("/members/{member_id}")
def put_members(member_id : int , update: PostMembers) : 
    for index,member in enumerate(members) : 
        if member["id"]  == member_id : 
            update_member = update.model_dump()
            update_member["id"]  = member_id  
            members[index]  = update_member 
            return update_member  

    raise HTTPException( 
        status_code = 404 , 
        detail =f"With id {member_id} not found"
    )

@app.patch("/members/{member_id}") 
def patch_members (member_id : int , update: PatchMembers) : 
    if update.duration is not None and update.duration <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the duration must be above 0"
        )
    if update.fee is not None and update.fee <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Ensure that the fee must be above 0"
        )

    for index , member in enumerate(members) : 
        if member["id"] == member_id : 
            update_data = update.model_dump(exclude_unset=True) 
            members[index].update(update_data)
            return members[index]
    raise HTTPException (
        status_code= 404 ,
        detail= f"With id {member_id} not found"
    ) 

@app.delete("/members/{member_id}")
def delete_members(member_id : int) : 
    for index,member in enumerate(members)  : 
        if member["id"] == member_id : 
            del members[index]
            return { 
                "message" : f"With id {member_id} deleted" , 
                "details" : member
            }
    raise HTTPException (
        status_code= 404 , 
        detail= f"With id {member_id} not found"
    )

'''


'''
from fastapi import FastAPI  , HTTPException  
from pydantic import BaseModel  

app = FastAPI()    

class PostPlants (BaseModel) : 
    name   : str  
    category : str  
    price : float  
    quantity : int  
    sunlight:str 
    available : bool 


class PatchPlants  (BaseModel) : 
    name : str  | None = None  
    category  : str | None = None  
    price : float | None = None  
    quantity : int  | None = None  
    sunlight : str  | None = None  
    availabl  : bool  | None  = None  
    
plants = [
    {
        "id": 1,
        "name": "Rose",
        "category": "Flower",
        "price": 250,
        "quantity": 20,
        "sunlight": "Full",
        "available": True
    },
    {
        "id": 2,
        "name": "Aloe Vera",
        "category": "Medicinal",
        "price": 180,
        "quantity": 35,
        "sunlight": "Partial",
        "available": True
    },
    {
        "id": 3,
        "name": "Mango",
        "category": "Fruit",
        "price": 500,
        "quantity": 0,
        "sunlight": "Full",
        "available": False
    },
    {
        "id": 4,
        "name": "Snake Plant",
        "category": "Indoor",
        "price": 400,
        "quantity": 12,
        "sunlight": "Low",
        "available": True
    }
]


@app.get("/plants")
def get_plants() : 
    if not plants : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Plants not found"
        )
    return plants


@app.get("/plants/filter")    
def  get_plants_by_querry (category : str | None = None , sunlight  : str | None = None , available : bool | None = None) : 
    filtered_plants = plants  

    if category is not None : 
        filtered_plants  = [  
            c for c in filtered_plants  
            if c["category"].lower() == category.lower()
        ]

    if sunlight is not None : 
        filtered_plants = [ 
            s for s in filtered_plants  
            if s["sunlight"].lower() == sunlight.lower()
        ]

    if available is not None : 
        filtered_plants = [ 
            a for a in filtered_plants  
            if a["available"]== available
        ]

    if not filtered_plants : 
        raise HTTPException ( 
            status_code= 404 , 
            detail= "Not filtered plants found"
        )
    return filtered_plants


@app.get("/plants/{plant_id}")
def get_plant_by_path (plant_id : int) : 
    for  p in plants : 
        if p["id"] == plant_id : 
            return p   

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"with id {plant_id} not found"
    ) 


@app.put("/plants/{plant_id}")
def put_plant (plant_id:int , putplant  : PostPlants  ) : 
    for  index , p in enumerate (plants) : 
        if p["id"] == plant_id :  
            update_member = putplant.model_dump ( )
            update_member["id"] = plant_id  
            plants[index] = update_member  
            return update_member 

    raise HTTPException ( 
        status_code= 404 , 
        detail=f"with id {plant_id} not found"
    )


@app.delete("/plants/{plant_id}")
def delete_plant (plant_id : int) : 
    for index, p   in enumerate (plants)  : 
        if p["id"] == plant_id : 
            del plants[index]  
            return { 
                "message " : f"with id {plant_id} deleted" , 
                "details" : p
            }

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"with id {plant_id} not found"
    )
    





@app.post ("/plants")
def post_plants (postplants : PostPlants) : 
    if postplants.name.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensures that the name not be empty"
        )

    if postplants.category not in ["Flower", "Fruit", "Medicinal", "Indoor"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please  make sure category only Flower, Fruit, Medicinal, Indoor"
        )

    if postplants.price <=0   : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please the price must be above 0"
        )

    if postplants.quantity < 0 :  
        raise HTTPException ( 
            status_code= 400 , 
            detail="Qunatity must be positive number"
        )

    if postplants.sunlight  not in ["Full", "Partial", "Low"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "sunlight only contain Full, Partial, Low"
        )

    if plants : 
        new_id   = plants[-1]["id"]+1  
    else : 
        new_id = 1  

    new_plants  = postplants.model_dump()
    new_plants["id"] = new_id  
    plants.append(new_plants)
    return new_plants  


@app.patch("/plants/{plant_id}")
def patch_plant (plant_id : int   , patchplant : PatchPlants) :   
    if patchplant.name is not None and patchplant.name.strip() == "" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "please ensure the name not be empty "
        )   

    if patchplant.category is not  None and patchplant.category not in ["Flower", "Fruit", "Medicinal", "Indoor"]  : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "category only contain Flower/Fruit/Medicinal "
        )

    if patchplant.sunlight is not None and patchplant.sunlight  not in ["Full", "Partial", "Low"] : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "sunlight only contain Full/Partial/Low"
        )     

    if patchplant.price is not None and patchplant.price <= 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Price must be above the  0 "
        )  

    if patchplant.quantity is not None and patchplant.quantity < 0 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "the quantity must be positive"
        )
    
    for index , p in enumerate (plants) : 
        if p["id"]  == plant_id : 
            change_plant  = patchplant.model_dump(exclude_unset=True)   
            plants[index].update(change_plant)
            return plants[index]

    raise HTTPException ( 
        status_code= 404 , 
        detail= f"with id {plant_id} not found"
    )
'''



''' 
parking = {
    "total_slots": 5,
    "vehicles": {
        "BA-1-1234": {"type": "Car", "entry_hour": 9},
        "BA-2-5678": {"type": "Bike", "entry_hour": 10},
        "BA-3-9999": {"type": "Car", "entry_hour": 11}
    }
}

class Parking:
    def __init__(self, parking_data):
        self.parking = parking_data
        
    def emptySlot(self):
        total = self.parking.get("total_slots", 0)
        used = len(self.parking.get("vehicles", {}))
        empty_slots = total - used
        print(f"Empty slots: {empty_slots}")
        return empty_slots

    def park(self, vehicle_num, vehicle_type, entry_hour):
        total = self.parking.get("total_slots", 0)
        vehicles = self.parking.get("vehicles", {})
        
        # Check if parking is full
        if len(vehicles) >= total:
            raise ValueError(f"The parking slot is full ({total}), Sorry!")
            
        # Check if vehicle is already parked
        if vehicle_num in vehicles:
            raise ValueError(f"The vehicle {vehicle_num} is already parked!")
            
        # CORRECTED: Add to the existing nested dictionary instead of overwriting it
        vehicles[vehicle_num] = {
            "type": vehicle_type,
            "entry_hour": entry_hour
        }
        print(f"Vehicle {vehicle_num} ({vehicle_type}) parked successfully at hour {entry_hour}.")

    def parking_fee(self, current_hours, vehicle_num):
        car_rate = 100
        bike_rate = 40
        vehicles = self.parking.get("vehicles", {})
        
        if vehicle_num not in vehicles:
            raise ValueError(f"Sorry, the vehicle number {vehicle_num} is not parked here.")
            
        info = vehicles[vehicle_num]
        v_type = info.get("type")
        entry = info.get("entry_hour")
        
        self.duration = current_hours - entry
        if self.duration < 0:
            raise ValueError("Current hour cannot be less than entry hour.")
            
        if v_type == "Car":
            fee = self.duration * car_rate
        elif v_type == "Bike":
            fee = self.duration * bike_rate
        else:
            fee = 0
            
        return f"Vehicle: {vehicle_num} ({v_type}) | Hours: {self.duration} | Total Fee: Rs. {fee}"


    def leaver_parking(self,v_num ,parking_fee) : 
        vehicles = self.parking.get("vehicles"  , {})
        
        if v_num not in vehicles : 
            raise ValueError (f" vehicles number {v_num} not parking here")   


        info  = vehicles[v_num]
        
        print(f"vehicles number : {v_num} type : {info['type']} duration : {self.duration} and fee is {parking_fee}")

        del vehicles[v_num]

if __name__ == "__main__":
    p1 = Parking(parking)
    

    p1.emptySlot()
    
    v_num = input("Enter vehicle number to park: ")
    v_type = input("Enter vehicle type (Car/Bike): ")
    e_hour = int(input("Enter entry hour: "))
    p1.park(v_num, v_type, e_hour)
    p1.emptySlot()

    vehicle_num = input("\nEnter the vehicle number to checkout: ")
    current_hours = int(input("Enter the current hour: "))
    fee= p1.parking_fee(current_hours, vehicle_num)  
    print(fee)

    leave_VN   = input("Enter the vehicle Number :: ")
    p1.leaver_parking(leave_VN ,fee )  
    p1.emptySlot()

'''



''' 
from fastapi import FastAPI , HTTPException , BackgroundTasks 
from pydantic import BaseModel  
import asyncio 
import time  


app = FastAPI()

class UserRegister (BaseModel) : 
    user_name  : str  
    email : str  
    age : int  



def log_new_user(user_name : str , email:str) : 
    time.sleep(3)
    with open("user.text" ,"a") as f : 
        f.write(f"{user_name} - {email} \n")
    
    print(f"welcome {email} sent to ")
    

@app.post("/register")  
def fast (hey : UserRegister , background_task : BackgroundTasks) : 
    if hey.age < 18 :  
        raise HTTPException ( 
            status_code= 400  , 
            detail= "Age must be 18"
        )

    background_task.add_task(log_new_user , hey.user_name , hey.email)
    return {"message": "अकाउन्ट सफलतापूर्वक बन्यो!"}
'''


''' 

from fastapi import FastAPI
import asyncio  # async भित्र समय कुर्न र सँगसँगै काम चलाउन यो चाहिन्छ

app = FastAPI()

# १. बाहिरी सर्भरबाट मौसमको डेटा तान्ने नक्कली फङ्सन (मानौँ इन्टरनेटबाट आउन ३ सेकेन्ड लाग्छ)
async def fetch_weather_from_api(city: str):
    print(f"🌍 {city} को मौसम इन्टरनेटबाट तानिँदैछ...")
    await asyncio.sleep(3)  # वेटरले किचेनमा अर्डर दिएर अरू काम गर्न गयो
    return {"city": city, "temp": "22°C", "condition": "Sunny"}

# २. अर्को बाहिरी सर्भरबाट समाचार तान्ने फङ्सन (यसलाई २ सेकेन्ड लाग्छ)
async def fetch_news_from_api(city: str):
    print(f"📰 {city} को समाचार तानिँदैछ...")
    await asyncio.sleep(2)
    return [f"{city} मा आज मौसम सफा छ", f"{city} मा प्रविधिको विकास हुँदैछ"]


# ३. मुख्य API रुट (यहाँ दुवै काम सँगसँगै चलाउने जादु हेर!)
@app.get("/dashboard/{city}")
async def get_city_dashboard(city: str):
    # तरिका A: एक-एक गरेर पर्खिने (यसलाई ३ + २ = ५ सेकेन्ड लाग्छ)
    # weather = await fetch_weather_from_api(city)
    # news = await fetch_news_from_api(city)

    # तरिका B (प्रो लेभल): asyncio.gather() ले दुवै काम एकैपटक सुरु गर्छ! (जम्मा ३ सेकेन्डमै सकिन्छ!)
    weather, news = await asyncio.gather(
        fetch_weather_from_api(city),
        fetch_news_from_api(city)
    )

    return {
        "city": city,
        "weather_info": weather,
        "latest_news": news
    }
''' 


'''
from  fastapi import FastAPI  
import asyncio

app = FastAPI ()

async def translate_to_nepali (text:str) :  
    print (f"text translate hudai xa")
    await asyncio.sleep(2)
    return {f"Nepali translation of: {text}"}

@app.get("/translate")
async def translate (text:str) : 
    data = await translate_to_nepali (text)
    return  {"Translate" : data}
'''


    


''' 
from fastapi import FastAPI 
import asyncio
import random
app  = FastAPI()

async def check_spam (email_text : str) : 
    print(f"checking the email")
    await asyncio.sleep(2)
    
    if "win money" in email_text.lower() : 
        return {"is_spam" : True}
    return {"is_spam" : False}
    

async def check_sentiment (email_text : str) : 
    print (F"cheking the sentiment")
    await asyncio.sleep(3)  

    s  = ["Positive" ,"Neutral"]
    return {f"email": email_text  ,
   "sentiment": random.choice(s)}  


    
@app.post("/analyze-email")
async def check (email_text :str) : 
    spam, sentiment  = await asyncio.gather( 
        check_spam(email_text),
        check_sentiment(email_text)
    )
    return { 
        "email_text" : email_text , 
        "spam_checking" : spam ,  
        "check_sentiment"  : sentiment
    }
'''


''' 
import random
from fastapi import FastAPI  , BackgroundTasks
from pydantic import BaseModel
import time 
  
app  = FastAPI()

class PostPhoneNumber (BaseModel) : 
    phone_number : str 

def dispatch_sms (phone : str , otp_code : int) : 
    time.sleep(3) 
    print(f"SMS sent to {phone} with OTP: {otp_code}")

@app.post("/send-otp")
def send (post : PostPhoneNumber , background_task : BackgroundTasks) : 
    background_task.add_task(dispatch_sms , post.phone_number , random.randint(1000,9999))
    return {"message" : "OTP पठाइएको छ, कृपया मोबाइल चेक गर्नुहोस्"}
'''


'''
from fastapi import FastAPI 
import asyncio
import random


app = FastAPI()

async def fetch_stock_price (company:str) : 
    print(f"fetching the stock price......")
    await asyncio.sleep(3)
    return random.randint(200,1500)

@app.get("/stock/{company}")
async def get_company_price(company:str) : 
    data  = await fetch_stock_price  (company)
    return {  
        "company" : company  , 
        "price_npr" : data
    }
'''



''' 

import time
from fastapi  import FastAPI ,HTTPException ,BackgroundTasks  
from pydantic import BaseModel

app = FastAPI()

class PurchaseItem (BaseModel) : 
    item_name  : str  
    quantity : int  
    customer_email : str  

def generate_invoice (item:PurchaseItem) : 
    time.sleep(4)
    with open("sales.txt" , "a") as f : 
        f.write(f"{item.item_name} - {item.quantity} - {item.customer_email} \n")
        print(f"{item.item_name} saved on")

@app.post("/checkout")
def save_item(background_tasks : BackgroundTasks , item : PurchaseItem)  :  
    if item.quantity < 1 or item.quantity > 10 : 
        raise HTTPException(
            status_code= 400 , 
            detail="१ देखि १० वटा सम्म मात्र अर्डर गर्न मिल्छ"
        )
    
    background_tasks.add_task(generate_invoice ,item)
    return {"message":"Item succesfully purchased"}
    
''' 


''' 
import random
from fastapi import FastAPI , BackgroundTasks , HTTPException  
import time 
import asyncio 
from pydantic import BaseModel  

app = FastAPI()


class Save(BaseModel) : 
    text :str  

async def detect_language (text :str) : 
    print (f"detecting the language........")
    await asyncio.sleep(2)
    return random.choice(["English" ,"Nepali"])


    

async def count_words (text :str) : 
    print(f"Counting the world")   
    await asyncio.sleep(3)
    return  len(text.split())

def save_analytics(text :str , lang : str , words : int) : 
    with open ("analytics.txt" ,"a" ,encoding="utf-8") as f : 
        f.write (f"{text} - {lang} - {words} \n")
        print(f"{text} saved on analytics.txt")

@app.post("/full-analysis")
async def full_analysis (save : Save  , background_tasks : BackgroundTasks) : 
    user_text   = save.text 
    detect_lang , total_words = await asyncio.gather ( 
        detect_language(user_text) , 
        count_words(user_text)
    )
    background_tasks.add_task(save_analytics , user_text , detect_lang , total_words)

    return { 
        "text": user_text,
        "language": detect_lang,
        "word_count": total_words
    
    }
'''



''' 
from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/random-joke")
async def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    
    # १. Async क्लाइन्ट खोल्ने
    async with httpx.AsyncClient() as client:
        # २. बाहिरी लिंकबाट डेटा आउन्जेल पर्खिने (सर्भर जाम नगरी!)
        response = await client.get(url)
        # ३. आएको JSON डेटालाई डिक्सनरीमा बदल्ने
        data = response.json()
        
    return {
        "setup": data["setup"],
        "punchline": data["punchline"]
    }
'''

''' 
from fastapi import FastAPI , HTTPException , File , UploadFile 
app   = FastAPI()

@app.post("/upload-any")
async def upload_any (file : UploadFile = File(...)) : 
    content  = await file.read()

    return { 
        "File_name" : file.filename , 
        "File_type" : file.content_type         
        ,"file_Size": len(content)
    }

@app.post ("/only-csv")
async def upload_csv (file : UploadFile = File(...)) : 
    if not file.filename.endswith(".csv") : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "its support only csv file"
        )
    
    content  = await file.read()

    text_data  = content.decode("utf-8")
    lines  =text_data.splitlines()

    return { 
        "message" : "safalta purba save bhayo" , 
        "total row" : len(lines) , 
        "data" : lines
    }
'''


''' 
from fastapi import  FastAPI , File , UploadFile   , HTTPException

app = FastAPI()


@app.post("/predict-image")
async def predict_image (file : UploadFile = File(...)) : 
    if not file.filename.endswith((".jpg", ".png")) : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= f"{file.filename} not a img or png "
        )
    
    content =  await file.read()
    return { 
        "message" : "safalta purba predict bhayo" , 
        "file_name" : file.filename , 
        "file_type" : file.content_type , 
        "phot_size" : len(content)
    }
'''


'''

from fastapi import FastAPI , File , UploadFile  ,HTTPException 
app  = FastAPI()


@app.post("/predict-csv")
async def predict_csv (file : UploadFile = File(...)) :     
    if not file.filename.lower().endswith(".csv") : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= f"{file.filename} not csv file"
        ) 
    
    content = await file.read()

    lines  = content.decode("utf-8").splitlines()

    result  = []
    for line in lines : 
        if line.strip(): 
            num  = float(line)
            result.append(num * 1500)
    return { 
        "prediction" :  result, 
        "file_name" : file.filename , 
        "file_type" : file.content_type 
    }

''' 


''' 

from fastapi import FastAPI ,File , UploadFile , BackgroundTasks ,HTTPException 


app  = FastAPI()

def save_audit_log(filename: str, size: int) : 
    with open ("receipt_logs.txt" , "a") as f : 
        f.write(f"uploaded: {filename} | size : {size} \n")
    print(f"photo ko details receipt_logs.txt ma save bhayeko xa")

@app.post("/scan-receipt")

async def get_image (background_task : BackgroundTasks  , file_name : UploadFile = File(...)) : 
    if not file_name.filename.lower().endswith((".jpg",".jpeg" ,".png")) : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="please only submit photo"
        )

    content  = await file_name.read()
    background_task.add_task(save_audit_log , file_name.filename ,len(content) )
    return { 
        "status": "Receipt scanned" , 
        "file_name" : file_name.filename , 
        "detected_total" : len(content)
    }

''' 



''' 
from fastapi import FastAPI  , HTTPException , File , UploadFile  
import httpx 


app  = FastAPI()
@app.post("/convert-csv")

async def convert (file : UploadFile = File(...)) : 
    if not file.filename.endswith(".csv"): 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Its support only csv file"
        )

    async with httpx.AsyncClient(timeout=15.0) as client : 
        response  = await client.get("https://open.er-api.com/v6/latest/USD](https://open.er-api.com/v6/latest/USD")
        data =  response.json()
        nepali_rate  = data["rates"]["NPR"]

    content    = await file.read()
    lines  = content.decode("utf-8").splitlines()

    nepali_rupess = []
    for  line  in lines : 
        if line.strip() : 
            usd_amount = float(line)
            convereted = round(usd_amount *nepali_rate , 2) 
            nepali_rupess.append(convereted)
    return { 
        "USD_to_npr_rate" : nepali_rate , 
        "converted_npr_list" : nepali_rupess
    
    }
'''

'''  
import asyncio
from fastapi import FastAPI,File,UploadFile   , HTTPException , BackgroundTasks
import httpx

app   = FastAPI()

def notify_admin(filename: str, rows: int , content_type) : 
    print(f"Admin Alert: {filename} with {rows} rows queued for training. content type : {content_type}")


async def check_model_server(client : httpx.AsyncClient) : 
    print("checking the model server.......")
    url ="https://httpbin.org/get"
    response  = await client.get(url)
    return response.status_code 

async def check_storage_server (client:httpx.AsyncClient) : 
    print("checking  the storage server")    
    url   = "https://api.github.com"
    response  = await client.get(url)
    return response.status_code
    



@app.post("/validate-dataset")
async def  valid (backgroundtasks : BackgroundTasks , file : UploadFile= File(...) ) : 
    if not file.filename.endswith(".csv") : 
        raise HTTPException ( 
            status_code=400 ,  
            detail= "ONLY CSV FILE"
        )

    content  = await file.read()
    lines  = content.decode("utf-8").splitlines()

    if len(lines)  <= 2 : 
        raise HTTPException ( 
            status_code= 400  ,
            detail= "Dataset too small"
        )

    async with httpx.AsyncClient (timeout=15.0) as client : 
        model_server  , storage_server = await asyncio.gather ( 
            check_model_server(client),
            check_storage_server(client)
        )
        
    backgroundtasks.add_task(notify_admin ,file.filename ,len(lines) , file.content_type)
    return { 
        "filename" : file.filename , 
        "total_rows":len(lines) , 
        "model_server_status" : model_server , 
        "storage_server_status" : storage_server
    }
''' 


''' 
#CORS AND API SECURITY KEY 

from fastapi import FastAPI, HTTPException, Security
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader

app = FastAPI()

# ==========================================
# १. CORS सेटअप (React फ्रन्टएन्डलाई अनुमति दिने)
# ==========================================
origins = [
    "http://localhost:3000",  # Create React App को लागि
    "http://localhost:5173",  # Vite + React को लागि
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # माथिका २ ठेगानालाई मात्र छिर्न दिने
    allow_credentials=True,
    allow_methods=["*"],         # GET, POST, आदि सबै चल्ने
    allow_headers=["*"],         # सबै हेडरहरू चल्ने
)

# ==========================================
# २. API Key सुरक्षा गार्ड (Security Guard)
# ==========================================
SECRET_API_KEY = "nepal-ai-2026"  # हाम्रो गोप्य साँचो
api_key_header = APIKeyHeader(name="X-API-Key")

# यो फङ्सनले साँचो जाँच गर्छ
def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != SECRET_API_KEY:
        raise HTTPException(
            status_code=403,
            detail="पहुँच अस्वीकृत! गलत API Key पठाउनुभयो।"
        )
    return api_key

# ==========================================
# ३. रुटहरू (Public vs Protected)
# ==========================================

# यो खुल्ला रुट हो — जोसुकैले हेर्न सक्छ (साँचो चाहिँदैन)
@app.get("/")
def home():
    return {"message": "स्वागत छ! यो खुल्ला पेज हो।"}

# यो सुरक्षित ML रुट हो — 'verify_api_key' पास नभई भित्र छिर्न पाइँदैन!
@app.post("/predict-secret", dependencies=[Security(verify_api_key)])
def predict_secret(house_area: float):
    price = house_area * 15000
    return {
        "status": "Authorized Access",
        "predicted_price": price
    }
'''



'''
from fastapi import FastAPI , Security  , HTTPException 
from fastapi.security import APIKeyHeader  

app  = FastAPI()

api_pwd  = "nepal123"
api_key_headers = APIKeyHeader(name="X-API-Key")

def check_password(user_password : str   = Security(api_key_headers)) : 
    if user_password != api_pwd : 
        raise HTTPException ( 
            status_code=403 , 
            detail="Sorry Password milena"
        )
    return user_password

@app.get("/public")
def public_access() : 
    return {
        "message" : "sabai lai khulla"
    }

@app.get("/private",dependencies=[Security(check_password)])
def private() : 
    return { 
        "message" : "Gopya data bhetiyo"
    }
'''


''' 

#(Async / asyncio.gather + httpx)
from fastapi import FastAPI  
import httpx  
import asyncio 

app = FastAPI()


async def  get_eth_price(client : httpx.AsyncClient) : 
    url  = "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd"  
    
    response  = await client.get(url)
    data = response.json()
    return data["ethereum"]["usd"]

async def get_ktm_weather(client : httpx.AsyncClient): 
    url  ="https://api.open-meteo.com/v1/forecast?latitude=27.7172&longitude=85.3240&current_weather=true"

    response  = await client.get(url)
    data = response.json()
    return data["current_weather"]["temperature"]

@app.get("/live-dashboard")
async def live_dashboard () : 
    async with httpx.AsyncClient(timeout=15.0) as client :   
        eth_price , ktm_weather  = await asyncio.gather ( 
            get_eth_price(client) , 
            get_ktm_weather (client)
        )
    
    return { 
        "etherum_usd" : eth_price  , 
        "kathmandu_temp" : ktm_weather
    }

'''




''' 
#(BackgroundTasks):
from fastapi import FastAPI , BackgroundTasks  , HTTPException
from pydantic import BaseModel  
import time

class Feedback(BaseModel) : 
    username  : str  
    rating : int  
    comment : str 


app = FastAPI()


def write_feedback_to_file(username, rating, comment) :   
    time.sleep(4)
    with open ("feedback.txt" ,"a") as f : 
        f.write(f"username : {username} - rating : {rating} - comment : {comment} \n") 
    print("feedback save bhayesakeo ")

@app.post("/submit-feedback")
def user_feedback(feedback : Feedback , backgroundtasks : BackgroundTasks) : 
    if feedback.rating > 5 or  feedback.rating < 1 : 
        raise HTTPException (
            status_code= 400 ,
            detail= "rating must be between 5 to 1")  

    backgroundtasks.add_task(write_feedback_to_file , feedback.username , feedback.rating , feedback.comment)
    return { 
        "message" : "Feedback received, thank you!"
    }

'''


''' 
#(UploadFile + File):
from statistics import mean
from fastapi import FastAPI, HTTPException, File, UploadFile

app = FastAPI()

@app.post("/analyze-marks")
async def get_csv(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="It supports only csv file"
        )

    content = await file.read()
    lines = content.decode("utf-8").splitlines()

    float_number = []
    for num in lines:
        if num.strip():
            n = float(num)
            float_number.append(n)

    if len(float_number) < 1:
        raise HTTPException(
            status_code=400,
            detail="Sorry the list is empty"
        )

    return {
        "total_students": len(float_number),
        "average_marks": round(mean(float_number), 2),
        "highest_mark": max(float_number)  
    }
'''



''' 
#(CORSMiddleware + APIKeyHeader)
from fastapi import FastAPI ,Security  , HTTPException
from fastapi.security import APIKeyHeader 
from fastapi.middleware.cors import CORSMiddleware  

app = FastAPI()

app.add_middleware (
    CORSMiddleware , 
    allow_origins  = ["http://localhost:3000", "http://localhost:5173"] , 
    allow_methods  = ["*"] , 
    allow_headers = ["*"]
)

api_key_headers = APIKeyHeader(name = "X-Secret-Key")
verify_key = "ml-deploy-2026"

def check_password(User_pw : str  = Security(api_key_headers)) : 
    if User_pw != verify_key : 
        raise HTTPException ( 
            status_code=403 , 
            detail="The password is wrong"
        )
    return User_pw  


@app.get("/staus")
def free() : 
    return { 
        "server" : "online"
    }

@app.post("/secret-calc" , dependencies= [Security(check_password)])  
def private (a: int , b : int) : 
    return { 
        "sum" : a + b , 
        "product" : a * b 
    }
'''


''' 
from fastapi import FastAPI, HTTPException, Security, UploadFile, File, BackgroundTasks
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI()

# १. CORS सेटअप
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# २. API Key सुरक्षा गार्ड
api_pw = "hr-secret-999"
api_key_header = APIKeyHeader(name="X-API-Key")

def check_password(user_pw: str = Security(api_key_header)):
    if user_pw != api_pw:
        raise HTTPException(
            status_code=403,
            detail="The password is wrong"
        )
    return user_pw

# ३. Background Task फङ्सन
def log_hr_request(filename: str, count: int):
    with open("hr_audit.log", "a") as f:
        f.write(f"Processed {filename} for {count} employees\n")
    print("Data haru hr_audit.log ma save bhayesakeko")

# ४. मुख्य सुरक्षित रुट
@app.post("/predict-salaries", dependencies=[Security(check_password)])
async def protected_routes(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV file"
        )

    # बाहिरी API बाट लाइभ NPR रेट तान्ने
    url = "https://open.er-api.com/v6/latest/USD"
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(url)
        data = response.json()
        nepali_rate = data["rates"]["NPR"]

    # CSV फाइल पढ्ने र अनुभव अनुसार तलब निकाल्ने
    content = await file.read()
    lines = content.decode("utf-8").splitlines()

    nepali_rupees = []
    for i in lines:
        if i.strip():
            exp = float(i)
            usd_salary = 500 + (exp * 200)
            converted = round(usd_salary * nepali_rate, 2)
            nepali_rupees.append(converted)

    # पछाडि लग फाइलमा सेभ गर्ने काम थप्ने
    total_count = len(nepali_rupees)
    background_tasks.add_task(log_hr_request, file.filename, total_count)

    # युजरलाई नतिजा पठाउने
    return {
        "exchange_rate_npr": nepali_rate,
        "total_employees": total_count,
        "salaries_npr": nepali_rupees
    }
''' 


'''
#LIFESPAN  
from contextlib import asynccontextmanager  
from fastapi import FastAPI  
import time


app_state  = {}

@asynccontextmanager
async def lifespan(app:FastAPI) : 
    print("system running hudai xa.......")
    time.sleep(2)
    app_state["multiplier"]  = 50  
    app_state["model_version"] = "v2.5-Pro"
    print("System ready.......")

    yield 

    app_state.clear()
    print("system shutting down.....")

app = FastAPI(lifespan=lifespan)

@app.get("/predict-score")
def user (points : int) : 
    final_score    = app_state["multiplier"] * points  

    return { 
        "version" : app_state["model_version"] , 
        "final_score" : final_score
    }


'''



'''
from contextlib import asynccontextmanager
from fastapi import FastAPI 
import httpx


app_state = { }

@asynccontextmanager
async def lifespan(app : FastAPI) : 
    print(f"app state client start hudai xa............")
    url   = "https://open.er-api.com/v6/latest/USD"
    async with httpx.AsyncClient(timeout=15.0) as client : 

        response  = await client.get(url)
        data = response.json()
    
        app_state["npr_rate"]  = data["rates"]["NPR"]
        print("data load bhayo..........")  
    
    yield  
    app_state.clear()
    print("system-shutting down.........")


app = FastAPI(lifespan=lifespan )

@app.post("/usd-to-npr")
def nepali_rate (usd:float) : 

    fetch  = app_state["npr_rate"]   * usd
    return { 
        "usd" : usd
        ,"npr" : fetch
    }
    

'''



'''  
#async,await,backgrount task, fileupload, api key security , corsmiddleware , life span

from fastapi import FastAPI , BackgroundTasks , File, HTTPException, Security , UploadFile   
from contextlib import asynccontextmanager  
from fastapi.security import APIKeyHeader  
from fastapi.middleware.cors import CORSMiddleware    
import httpx


system_store  ={}

@asynccontextmanager  
async def lifespan(app:FastAPI) : 
    print("program started........")
    system_store["engine_name"] = "NepalPay-AI-v1"
    system_store["service_fee_npr"]= 150.0 
    print("data saved .......")

    yield  

    system_store.clear()
    print("system is closed ........")

app  = FastAPI(lifespan=lifespan)

app.add_middleware( 
    CORSMiddleware , 
    allow_origins = ["http://localhost:5173"],
    allow_methods  =["*"] , 
    allow_headers = ["*"])

api_key_headers  = APIKeyHeader(name="X-Enterprise-Key")

def check_pw (user_pw : str =Security(api_key_headers)) : 
    if user_pw != "fintech-nepal-2026" : 
        raise HTTPException ( 
            status_code= 403 , 
            detail="the password is incorrect"
        )
    return user_pw 

def write_audit_trail(filename:str , total_txns :int) : 
    with open("remittance_audit.log" ,"a") as f: 
        f.write(f"Engine: {system_store['engine_name']} | File: {filename} | Count: {total_txns}\n")

    print(f"data haru remittance_audit.log ma save bhayesakeo")

@app.post("/process-remittance" , dependencies=[Security(check_pw)])
async def  csv_file (background_tasks: BackgroundTasks , file:UploadFile = File(...)) : 
    if not file.filename.lower().endswith(".csv") : 
        raise HTTPException ( 
            status_code= 400  , 
            detail="ONLY CSV......."
        )
    url  ="https://open.er-api.com/v6/latest/USD"
    async with httpx.AsyncClient(timeout=15.0) as client : 
        response  = await client.get(url)   
        data = response.json()

        nepali_rate = data["rates"]["NPR"]

        content  = await file.read()
        lines  = content.decode("utf-8").splitlines()
        fee = system_store["service_fee_npr"]

        final_npr_amount  = []
        for  line  in lines : 
            if line.strip() : 
                usd_val  =float(line.strip())
                npr_total  = round((usd_val  * nepali_rate) + fee , 2)
                final_npr_amount.append(npr_total)

        total_txns = len(final_npr_amount)
        background_tasks.add_task(write_audit_trail,file.filename , total_txns)  

    return {"engine": system_store["engine_name"], "live_usd_npr": nepali_rate , "total_transactions": total_txns, "final_npr_amounts": final_npr_amount}
    
'''


''' 
from fastapi import FastAPI 
from contextlib import asynccontextmanager

nlp_state  = {}

@asynccontextmanager
async def lifespan (app : FastAPI) : 
    print("programm is started.........")

    nlp_state["model_name"] ="nepali-bert-v1"
    nlp_state["confidence_threshold"] = 0.75  
    print("NLP model ready in memory")

    yield  
    nlp_state.clear()
    print("NLP model cleared from memory")


app  = FastAPI(lifespan = lifespan)
@app.get("/model-info")

def model_info () : 
    return { 
        "model_name" : nlp_state["model_name"]
        ,"confidence_threshold"  : nlp_state["confidence_threshold"]
    }
'''



'''
from fastapi import FastAPI , HTTPException , BackgroundTasks , File , UploadFile ,Security
from fastapi.security import APIKeyHeader  
from fastapi.middleware.cors import CORSMiddleware  
from contextlib import asynccontextmanager 
 
farm_config   = {}

@asynccontextmanager 
async def lifespan (app : FastAPI) : 
    print("the programm is started........")
    farm_config["max_safe_temp"]  = 35.0  
    
    print(f"farm config loaded into ram........")

    yield 

    farm_config.clear()
    print(f"the programm is stop ...........")

app = FastAPI(lifespan=lifespan)

api_key_header = APIKeyHeader(name="X-Sensor-Key")
def check_pw (user_pw  : str = Security(api_key_header))  : 
    if user_pw != "sensor-auth-77" : 
        raise HTTPException ( 
            status_code=403 , 
            detail="Password is wrong"
        )
    return user_pw

def log_high_temp(filename: str , alert_count :int) : 
    with open("temp_alerts.log" ,"a") as f : 
        f.write(f"File: {filename} | High Temp Alerts: {alert_count}\n")

    print("data is saved on log file")

@app.post("/check-temps" ,dependencies=[Security(check_pw)])
async def temp (backgroundtasks : BackgroundTasks , file : UploadFile = File(...)) : 
    if not file.filename.lower().endswith(".csv") : 
        raise HTTPException ( 
            status_code= 400  , 
            detail="ONLY CSV FILE"
        )
    content  = await file.read()
    lines = content.decode("utf-8").splitlines()
    max_temp  = farm_config["max_safe_temp"]

    high_temp  =  [ 
        float(line.strip())
        for line in lines 
        if line.strip() and float(line.strip()) > max_temp
    ]

    alert_count  = len(high_temp)

    backgroundtasks.add_task(log_high_temp,file.filename ,alert_count)   


    return {"filename": file.filename, "max_safe_temp":max_temp, "high_temp_alerts": alert_count}

''' 



''' 
from fastapi import FastAPI
import asyncio 
import httpx

app = FastAPI()



async def get_random_quote(client:httpx.AsyncClient): 
    print("random quote is fetching...")
    url = "https://dummyjson.com/quotes/random"

    response  = await client.get(url)
    data = response.json()

    return data["quote"]

async def get_random_user_city(client:httpx.AsyncClient) : 
    print("random user city fetching...")
    url = "https://dummyjson.com/users/1"

    response = await  client.get(url)
    data = response.json()

    return data["address"]["city"]

@app.get("/system-pulse")
async def system_pulse () :
    async with httpx.AsyncClient(timeout=15.0) as client : 
        random_quote , random_user_city = await asyncio.gather(
            get_random_quote(client) ,
            get_random_user_city(client)

        ) 
    return {"daily_quote": random_quote, "sample_city": random_user_city}

'''    


'''
from fastapi import FastAPI , File , UploadFile , BackgroundTasks   ,HTTPException
app  = FastAPI()

def record_word_audit (filename:str , words:int) : 
    with open ("word_audit.log" , "a") as  f : 
        f.write(f"File: {filename} | Words: {words}\n")
    print("file saved successfully in word_audit")
    

@app.post("/count-words")
async def upload_file (background_tasks : BackgroundTasks, file : UploadFile = File(...)) : 
    if not file.filename.lower().endswith((".csv" ,".txt")) : 
        raise HTTPException ( 
            status_code=400 , 
            detail="ONLY THE CSV OR TXT FILE"
        )  

    content  = await file.read()
    lines  = content.decode("utf-8")

    word_count   =  len(lines.split())

    background_tasks.add_task(record_word_audit , file.filename , word_count)
    return { 
        "message" :"Thank you the  file uploaded" , 
        "filename" : file.filename , 
        "word_count" : word_count  , 
        "file_type" : file.content_type 
    }
'''


''' 
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Security, File, UploadFile, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader

warehouse_state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("system is started....")
    warehouse_state["min_stock"] = 10
    print("loaded into ram .........")

    yield

    warehouse_state.clear()
    print("the system is closed......")


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key_header = APIKeyHeader(name="X-Warehouse-Key")


def check_pw(user_pw: str = Security(api_key_header)):
    if user_pw != "stock-guard-2026":
        raise HTTPException(
            status_code=403,
            detail="password is incorrect",
        )
    return user_pw


def log_reorder_alert(filename: str, low_stock_count: int):
    with open("reorder_alerts.log", "a", encoding="utf-8") as f:
        f.write(f"File: {filename} | Low Stock Items: {low_stock_count}\n")
    print("data saved on reorder_alerts.log file")


@app.post("/check-stock", dependencies=[Security(check_pw)])
async def check_stock(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="only CSV File supported",
        )

    content = await file.read()
    lines = content.decode("utf-8").splitlines()
    min_stock = warehouse_state["min_stock"]

    low_stock_items = [
        int(line.strip())
        for line in lines
        if line.strip() and int(line.strip()) < min_stock
    ]
    low_count = len(low_stock_items)

    background_tasks.add_task(log_reorder_alert, file.filename, low_count)

    return {
        "filename": file.filename,
        "min_stock": min_stock,
        "low_stock_items": low_count,
    }
'''




from fastapi import FastAPI , HTTPException  
from pydantic import BaseModel  

app   = FastAPI()


Todos  : list["Todo"] = []

class Todo(BaseModel) : 
    id :int   
    name : str  
    password  : str 
    completed  : bool = False  

class TodoResponse (BaseModel) : 
    id : int 
    name   : str  
    completed : bool  



@app.post("/todos")
def post_todo (todo : Todo) :   
    if todo.name.strip() =="" : 
        raise HTTPException ( 
            status_code= 400 , 
            detail="Please dont leave the empty"
        )  

    if  len(todo.password) <= 8 : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "The password length must be above "
        )  
    Todos.append(todo)
    return todo


        
