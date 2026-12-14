from fastapi import APIRouter     
import httpx  
import asyncio 

router  = APIRouter ( 
    prefix="/grid" , 
    tags=["Grid Live"]
)


async def fetch_solar_irradiance(client : httpx.AsyncClient): 
    print("solar irradiance fetching.........")
    url  = "https://api.open-meteo.com/v1/forecast?latitude=27.7172&longitude=85.3240&current=shortwave_radiation,temperature_2m"

    response  = await client.get(url)
    data = response.json()

    return data["current"]["shortwave_radiation"]


async def fetch_grid_advisory(client : httpx.AsyncClient):  
    print("grid advisory fetching........")
    url  ="https://dummyjson.com/todos/1"  
    response  = await client.get(url)
    data = response.json()
    return data["todo"]


@router.get("/status")
async def status () : 
    async with  httpx.AsyncClient(timeout=15.0) as client :  
        solar_irradance , grid_advisory  = await asyncio.gather ( 
            fetch_solar_irradiance(client)
            ,fetch_grid_advisory(client)
        )  
    return  {"region": "Bagmati", "solar_radiation_wm2": solar_irradance, "operator_note": grid_advisory}


