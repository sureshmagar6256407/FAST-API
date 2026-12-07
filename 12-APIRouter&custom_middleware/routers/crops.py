from fastapi import APIRouter

router = APIRouter(
    prefix="/crops",
    tags=["Crops"],
)


@router.get("/list")
def get_crops():
    return {
        "crops": ["Rice", "Maize", "Wheat"],
        "season": "Monsoon",
    }


@router.post("/recommend")
def recommend_crop(soil_ph: float):
    crop = "Potato" if soil_ph < 6.5 else "Soybean"
    return {
        "soil_ph": soil_ph,
        "recommended_crop": crop,
    }