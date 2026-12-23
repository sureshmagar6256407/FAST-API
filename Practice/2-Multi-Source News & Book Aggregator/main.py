from fastapi import FastAPI    , Request 
import time  
from routers import feed 

app  = FastAPI ()  

@app.middleware ("http")
async def  log_and_time_request (request  : Request , call_next) : 
    start_time  = time.time()
    print(f"Incomming -> {request.method} {request.url.path}")

    response   = await call_next(request)  
    process_time  = round(time.time() - start_time , 4)

    response.headers["X-Elapsed-Sec"]  = str(process_time)  

    print(f"Completed - > {request.url.path} processing_time -> {process_time} ")
    return response     


@app.get("/")
def main () : 
    return { 
        "message" :"it is the main page"}

app.include_router ( 
    feed.router
)  
    