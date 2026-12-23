from fastapi import APIRouter   , BackgroundTasks 
import httpx  
import asyncio  

router = APIRouter ( 
    prefix= "/feed" , 
    tags=["Feed"]
)


async def fetch_sample_post (client : httpx.AsyncClient) : 
    print("fetching the sample post from url ......")
    url   = "https://dummyjson.com/posts/1"  

    response  = await client.get(url)    
    data = response.json()
    return data["title"]

async def fetch_sample_product (client : httpx.AsyncClient) : 
    print("fetching the sample product from ulr.....")
    url  = "https://dummyjson.com/products/1" 

    response  = await client.get(url)
    data = response.json()

    return data["title"]

def save_feed_log (post_title : str , product_title: str) : 
    with open ("feed_history.log" ,"a") as f : 
        f.write(f"Post: {post_title} | Product: {product_title}\n")

    print(f"post title and product title save onto the feed history log file")

@router.get("/summary")
async def get_summary (background_task : BackgroundTasks) : 
    async with httpx.AsyncClient(timeout=15.0) as client :   
        sample_post , sample_product  = await asyncio.gather ( 
            fetch_sample_post (client) , 
            fetch_sample_product(client)
        )  

    background_task.add_task (save_feed_log , sample_post,sample_product)

    return {"featured_post": sample_post, "featured_product": sample_product}
 