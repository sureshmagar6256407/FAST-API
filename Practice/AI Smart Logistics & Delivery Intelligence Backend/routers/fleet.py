from fastapi import APIRouter
import httpx 
import asyncio

router  = APIRouter ( 
    prefix="/fleet" , 
    tags=["Fleet & Weather"]
)



async def get_ktm_weather (client  : httpx.AsyncClient) : 
    print("KTM ko weather fetch bhayerako xa......")
    url   = "https://api.open-meteo.com/v1/forecast?latitude=27.7172&longitude=85.3240&current_weather=true"

    response  = await client.get(url)
    data  = response.json()
    return data["current_weather"]["temperature"]


async def get_hub_quote (client : httpx.AsyncClient) : 
    print("HUB quote fetch bhayerako xa.....") 
    url  = "https://dummyjson.com/quotes/1"  

    response  = await client.get(url)
    data  = response.json()
    return data["quote"]

@router.get("/live-conditions")  
async def live_conditions () : 
    async with httpx.AsyncClient(timeout=15.0) as client : 
        ktm_weather  , hub_quote  = await asyncio.gather ( 
            get_ktm_weather (client)
            ,get_hub_quote(client)
        )  

    return    {"hub": "Kathmandu", "temperature_c": ktm_weather, "daily_brief": hub_quote}
