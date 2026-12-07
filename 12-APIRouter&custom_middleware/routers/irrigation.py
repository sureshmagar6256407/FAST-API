from fastapi import APIRouter

router = APIRouter(
    prefix="/irrigation",
    tags=["Irrigation"],
)


@router.get("/status")
def irrigation_status():
    return {
        "pump_status": "OFF",
        "moisture_level_pct": 48,
    }


@router.post("/toggle")
def toggle_pump(turn_on: bool):
    return {
        "pump_status": "ON" if turn_on else "OFF",
    }