from fastapi import FastAPI , Request
from contextlib import asynccontextmanager    
from fastapi.middleware.cors import CORSMiddleware

app_config = {}

@asynccontextmanager 
async def lifespan (app : FastAPI) : 
    print("program is started...")
    app_config["company"]  = "NepalExpress-AI"  
    app_config["overweight_limit_kg"]  = 25.0  

    print("data loaded into ram....") 

    yield 

    app_config.clear()
    print("program is stopeed")   


app    = FastAPI(lifespan=  lifespan)
app.add_middleware ( 
    CORSMiddleware  , 
    allow_origins=["http://localhost:5173"]  , 
    allow_methods=["*"]
    allow_headers=["*"]
)

@app.middleware("http")
async def log_and_time_request (request :Request , call_next ) :   pass  
