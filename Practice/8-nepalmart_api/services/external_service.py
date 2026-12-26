import httpx  


async def fetch_market_reference() : 
    url = "https://open.er-api.com/v6/latest/USD](https://open.er-api.com/v6/latest/USD"
    try :
        async with httpx.AsyncClient(timeout=5.0) as client  : 
            response  = await client.get(url) 
            response.raise_for_status()
            data = response.json()
    
            return {
                    "source": "open.er-api.com",
                    "base": data.get("base_code", "USD"),
                    "npr_rate": data.get("rates", {}).get("NPR"),
                    "status": "live",
                }

    except (httpx.RequestError , httpx.HTTPStatusError) : 
        return {
            "source": "fallback",
            "base": "USD",
            "npr_rate": None,
            "status": "unavailable",
        }
    

