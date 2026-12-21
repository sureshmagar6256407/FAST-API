import time  
from fastapi import Request  
from starlette.middleware.base import BaseHTTPMiddleware  


class RequestLoggerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        print(f"Incomming --> {request.method} {request.url.path }")
        response = await call_next(request)
        elapsed = round(time.time() - start, 4)
        response.headers["X-Process-Time"] = str(elapsed)  

        print(f"Completed --------> {request.url.path}processing time  {elapsed}")
        return response
