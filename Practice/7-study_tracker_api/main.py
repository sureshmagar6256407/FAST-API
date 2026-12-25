import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from routers import tasks, summary
from fastapi.middleware.cors import CORSMiddleware
from middleware.request_logger import RequestLoggerMiddleware

load_dotenv()

@asynccontextmanager   
async def lifespan(app : FastAPI) : 
    print("program is started...........")
    print("data loaded into ram.........")

    yield  

    print("Program is closed..........")  


x_api_key = APIKeyHeader(name="X-API-Key", auto_error=False)

def check_pw(user_pw: str = Security(x_api_key)):
    if user_pw != os.getenv("API_KEY"):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    return  user_pw 


app  = FastAPI(lifespan=lifespan , dependencies=[Security(check_pw)])

app.add_middleware (   
    CORSMiddleware  , 
    allow_origins=["http://localhost:5173"] , 
    allow_methods=["*"], 
    allow_headers=["*"]  
)


app.add_middleware ( 
    RequestLoggerMiddleware

)
app.include_router (tasks.router) 
app.include_router(summary.router) 