from fastapi import Security , HTTPException
from fastapi.security import APIKeyHeader  
from dotenv import load_dotenv  
import os


load_dotenv()
api_key_header  = APIKeyHeader(name="X-Mart-Key" ,auto_error=False)


def verify_api_key (user_pw  :  str | None = Security(api_key_header)):
    if not user_pw or user_pw != os.getenv("Mart_Key") :   
        raise HTTPException ( 
            status_code= 403 , 
            detail="Password is wrong"
        )
    return user_pw 
