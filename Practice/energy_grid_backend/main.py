from fastapi import FastAPI  
from contextlib import asynccontextmanager  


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
    