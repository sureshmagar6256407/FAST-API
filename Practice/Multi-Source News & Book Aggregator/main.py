from fastapi import FastAPI    , Request 
import time
app  = FastAPI ()

@app.middleware ("http")
async def  log_and_time_reques (request  : Request , call_next) : 
    start_time  = time.time()
    print(f"Incomming -> {request.method} {request.url.path}")

    response   = await call_next(request)  
    process_time  = round(start_time  - time.time() , 2)

    response[["X-Elapsed-Sec"]]   =  process_time  
    print(f"Completed - > {request.url.path} processing_time -> {process_time} ")
    return response  

