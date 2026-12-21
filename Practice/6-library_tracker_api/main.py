from  fastapi import FastAPI    , Security   ,  HTTPException 
from contextlib import asynccontextmanager    
from fastapi.security import APIKeyHeader  
from fastapi.middleware.cors  import CORSMiddleware  

from routers import books    , stats   
from middleware.request_logger import RequestLoggerMiddleware   
from data.store import API_KEY  


api_key_headers  = APIKeyHeader(name="X-API-Keys" ,auto_error= False)

def check_pw (user_pw : str  = Security(api_key_headers)) : 
    if user_pw != "lib-secret-2026" : 
        raise  HTTPException ( 
            status_code= 403 , 
            detail= "Password is wrong"
        )  
    return user_pw  



@asynccontextmanager  
async def lifespan (app:FastAPI) : 
    print("programm is started......")  

    yield  

    print("Program stoped........")
    
app  = FastAPI (lifespan= lifespan  , dependencies=[Security(check_pw)])

app.add_middleware ( 
    CORSMiddleware , 
    allow_origins=["*"] , 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(RequestLoggerMiddleware)
app.include_router(books.router)  
app.include_router (stats.router) 


