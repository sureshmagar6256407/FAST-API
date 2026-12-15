from fastapi import FastAPI     
from contextlib import asynccontextmanager 
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager 
async def lifespan (app : FastAPI) : 
    print("program is started.......")
    print("data loaded into ram.....")

    yield  
    