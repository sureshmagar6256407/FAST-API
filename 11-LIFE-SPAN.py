from contextlib import asynccontextmanager
from fastapi import FastAPI
import time

# १. लोड भएको ML मोडल राख्ने खाली डिक्सनरी (बक्स)
ml_models = {}

# २. Lifespan फङ्सन (सर्भर सुरु र बन्द हुँदा चल्ने)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- [STARTUP: सर्भर अन हुँदा चल्ने भाग] ---
    print("⏳ सर्भर स्टार्ट हुँदैछ... ML मोडल लोड गरिँदैछ...")
    time.sleep(2)  # मानौँ भारी मोडल लोड हुन २ सेकेन्ड लाग्यो
    
    # मोडललाई डिक्सनरी भित्र सेभ गर्ने (यहाँ डमी फङ्सनलाई मोडल मानिएको छ)
    ml_models["house_price_model"] = lambda area: area * 15000
    print("✅ ML मोडल सफलतापूर्वक RAM मा लोड भयो!")

    yield  # <--- यहाँ आएर सर्भर रोकिन्छ र युजरका रिक्वेस्टहरू लिन थाल्छ!

    # --- [SHUTDOWN: Ctrl+C थिचेर सर्भर बन्द गर्दा चल्ने भाग] ---
    print("🧹 सर्भर बन्द हुँदैछ... ML मोडल मेमोरीबाट सफा गरिँदैछ...")
    ml_models.clear()
    print("👋 मेमोरी सफा भयो, बाई!")


# ३. FastAPI एप बनाउँदा 'lifespan' जोड्ने
app = FastAPI(lifespan=lifespan)


# ४. अब रुट भित्र मोडल लोड गर्नै पर्दैन, सिधै 'ml_models' बाट तान्ने!
@app.post("/predict")
def predict_price(area: float):
    # पहिले नै लोड भइसकेको मोडल तान्ने
    model = ml_models["house_price_model"]
    predicted_price = model(area)
    
    return {
        "area_sq_ft": area,
        "predicted_price": predicted_price
    }