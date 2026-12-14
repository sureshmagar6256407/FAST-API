from fastapi import APIRouter 

router  = APIRouter ( 
    prefix="/meter" , 
    tags=["Meter"]
)