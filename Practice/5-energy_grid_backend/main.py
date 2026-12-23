from fastapi import FastAPI   , Request
from contextlib import asynccontextmanager    
import time
from fastapi.middleware.cors import CORSMiddleware
from routers import grid , meter  

grid_state = {} 


@asynccontextmanager  
async def lifespan (app : FastAPI) : 
    print (f"program is started ......")
    grid_state["grid_name"] = "BagmatiSmartGrid-AI"
    grid_state["peak_kwh_limit"]   = 15.0   

    print("data loaded into ram sucessfully.....")
    yield  

    grid_state.clear()
    print("program stopped.......")


app  = FastAPI(lifespan= lifespan , title="Energy grid backend")

app.add_middleware ( 
    CORSMiddleware , 
    allow_origins=["http://localhost:3000" ,"http://localhost:5173"] , 
    allow_credentials=True ,
    allow_methods=["*"] , 
    allow_headers=["*"]
)  

@app.middleware("http")
async def log_and_time_request (request : Request ,call_next) : 
    start_time  = time.time()
    print(f"Incomming --> {request.method} {request.url.path}")

    response  = await call_next(request)

    duration = round(time.time() - start_time ,4)
    response.headers["X-Grid-Latency"] = str(duration)  
    response.headers["X-Grid-Operator"] = "BagmatiSmartGrid-AI"  

    print(f"completed --> {request.url.path} duration --> {duration}")
    return response


app.include_router (grid.router)
app.include_router(meter.router)

@app.get("/")
def hello () : 
    return { 
        "message" : "hello"
    }