from fastapi import FastAPI  
from contextlib import asynccontextmanager  

app_config = {}

@asynccontextmanager 
async def lifespan (app : FastAPI) : 
    print("program is started...")
    app_config["company"]  = "NepalExpress-AI"  
    app_config["overweight_limit_kg"]  = 25.0  

    print("data loaded into ram....") 
    