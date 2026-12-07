from fastapi import FastAPI  ,Request 
from contextlib import asynccontextmanager    
from routers import triage
import time


clinic_state = {}
@asynccontextmanager  
async def lifespan  (app :FastAPI) : 
    print("the system is started.....x")
    clinic_state["high_fever_limit"] = 38.5 
    print("clinic state loaded into ram...")

    yield  

    clinic_state.clear()
    print("system stopped....")


app  = FastAPI (lifespan=lifespan)

@app.middleware("http")
async def  log_and_time_request (request : Request  , call_next) : 
    start_time  = time.time()
    print(f"Icomming_method -> {request.method} path-> {request.url.path}")
    response    = await call_next(request)

    process_time  = round(time.time() - start_time , 4)
    response.headers["X-Clinic-System"]= "SmartTriage-v1"  
    print(f"completed -> {request.url.path} time -> {process_time}")  
    return response  

app.include_router( 
    triage.router 
)

