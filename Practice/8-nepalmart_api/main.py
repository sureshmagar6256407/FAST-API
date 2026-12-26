from fastapi import FastAPI,Security 

from core.security import verify_api_key    
from routers import products
 
app  = FastAPI(dependencies=[Security(verify_api_key)])  



app.include_router (products.router)