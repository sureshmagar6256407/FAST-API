from fastapi import APIRouter     , Security   , HTTPException
from fastapi.security import APIKeyHeader  


router  = APIRouter ( 
    prefix="/shipments" , 
    tags=["Shipments AI"]

)


api_key_heaers  = APIKeyHeader (name="X-Logistics-Key")  

def check_pw (user_pw : str = Security(api_key_heaers)) : 
    if user_pw != "express-secret-2026" : 
        raise HTTPException ( 
            status_code= 403 , 
            detail="Password is incorrect"
        )
