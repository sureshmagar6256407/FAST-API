from fastapi import APIRouter  
import httpx 
import asyncio

router  = APIRouter ( 
    prefix="/fleet" , 
    tags=["Fleet & Weather"]
)



async def get_ktm_weather (client  : httpx.AsyncClient) : 
    print("KTM ko weather fetch bhayerako xa......")


async def get_hub_quote (client : httpx.AsyncClient) : 
    print("HUB quote fetch bhayerako xa.....")

@router.get("/live-conditions")  
async def live_conditions () : 
    async with httpx.AsyncClient(timeout=15.0) as client : 
        ktm_weather  , 