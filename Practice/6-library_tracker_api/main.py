from  fastapi import FastAPI  
from routers import books    , stats 


app  = FastAPI ()

app.include_router(books.router)  
app.include_router (stats.router)