from fastapi import FastAPI , Request
from contextlib import asynccontextmanager    
from fastapi.middleware.cors import CORSMiddleware
import time  
from  routers import fleet , shipments 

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
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.middleware("http")
async def log_and_time_request (request :Request , call_next ) :    
    start_time  =  time.time()
    print(f"Incomming -> {request.method} {request.url.path} ")

    response    = await call_next(request)

    duration   =  round (time.time() - start_time , 4)
    response.headers["X-Process-Time"]  = str (duration)
    response.headers["X-Powered-By"]  = "NepalExpress-AI"  
    print (f"Completed -> {request.url.path} duration -> {duration}")
    return response


app.include_router(fleet.router)
app.include_router (shipments.router)

@app.get("/")
def normal () : 
    return { 
        "message" : "hello"
    }