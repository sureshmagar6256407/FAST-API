import time
from fastapi import FastAPI, Request
from routers import crops, irrigation

app = FastAPI(title="Smart Farm API")


# ==========================================
# Custom Middleware (मुख्य main.py मा राखिन्छ)
# ==========================================
@app.middleware("http")
async def log_and_time_requests(request: Request, call_next):
    # १. रुट चल्नुभन्दा अघिको काम (Request आउँदा)
    start_time = time.time()
    print(f"Incoming -> {request.method} {request.url.path}")

    # २. अब वास्तविक रुट (crops वा irrigation) चलाउने
    response = await call_next(request)

    # ३. रुट चलिसकेपछिको काम (Response फर्कनुअघि)
    process_time = round(time.time() - start_time, 4)
    response.headers["X-Process-Time"] = str(process_time)
    print(f"Completed -> {request.url.path} in {process_time}s")

    # ४. अन्तिममा response फिर्ता पठाउनैपर्छ!
    return response


# ==========================================
# APIRouter हरू जोड्ने
# ==========================================
app.include_router(crops.router)
app.include_router(irrigation.router)


@app.get("/")
def home():
    return {"status": "Running"}