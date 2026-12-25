from fastapi import FastAPI  
from routers import tasks   , summary



app  =FastAPI()

app.include_router (tasks.router) 
app.include_router(summary.router)

