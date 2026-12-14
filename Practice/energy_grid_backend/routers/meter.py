from fastapi import APIRouter 

router  = APIRouter ( 
    prefix="/meter" , 
    tags=["Meter"]
)

router  = APIRouter( 
    prefix="/meter" , 
    tags=["Smart Meters"]
)