from fastapi import FastAPI  
from contextlib import asynccontextmanager  
from fastapi.middleware.cors import CORSMiddleware
grid_state = {} 


@asynccontextmanager  
def lifespan (app : FastAPI) : 
    print (f"program is started ......")
    grid_state["grid_name"] = "BagmatiSmartGrid-AI"
    grid_state["peak_kwh_limit"]   = 15.0   

    print("data loaded into ram sucessfully.....")
    yield  

    grid_state.clear()
    print("program stopped.......")


app  = FastAPI(lifespan= lifespan , title="Energy grid backend")

@app.add_middleware ( 
    CORSMiddleware , 
    allow_origins=["http://localhost:3000" ,"http://localhost:5173"] , 
    allow_methods=["*"] , 
    allow_headers=["*"]
)  

