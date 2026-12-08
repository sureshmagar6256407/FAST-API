from fastapi import FastAPI  , Request 
from routers  import workouts , sleep  
import time 

app  = FastAPI (title="health and fitness apix")

@app.middleware ("http")

async def log_and_time_request (request:Request , call_next) : 
    start_time  = time.time()
    print(f"Incomming : {request.method} {request.url.path}")

    response = await call_next(request)   
    
    process_time  = round(time.time() - start_time , 4)
    response.headers["X-API-Version"] = "1.0.0" 
    # response.headers["X-Process-Time"]  = str(process_time)
    print(f"completed -> {request.url.path} in {process_time}")
    return response

app.include_router(workouts.router)
app.include_router(sleep.router)

@app.get("/")
def home () : 
    return { 
        "staus" : "running"
    }
