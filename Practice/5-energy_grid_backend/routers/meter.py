from fastapi import APIRouter, BackgroundTasks, File, HTTPException, Security, UploadFile
from fastapi.security import APIKeyHeader

router = APIRouter(prefix="/meter", tags=["Smart Meters"])
api_key_header = APIKeyHeader(name="X-Grid-Token")


def check_pw(user_pw: str = Security(api_key_header)):
    if user_pw != "grid-admin-2026":
        raise HTTPException(
            status_code=403, detail="Password is incorrect."
        )
    return user_pw


def write_meter_audit(filename: str, total_readings: int, spike_count: int, total_kwh: float):
    with open("meter_audit.log", "a") as f:
        f.write(
            f"File: {filename} | Readings: {total_readings} | Spikes: {spike_count} | Total kWh: {total_kwh}\n"
        )
    print("Data saved to meter_audit.log")


@router.post("/upload-readings", dependencies=[Security(check_pw)])
async def upload_readings(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed.")

    content = await file.read()
    lines = content.decode("utf-8").splitlines()

    readings = []
    for line in lines:
        if line.strip():
            readings.append(float(line.strip()))

    peak_kwh_limit = 15.0
    spike_count = len([r for r in readings if r > peak_kwh_limit])
    total_kwh = sum(readings)

    background_tasks.add_task(
        write_meter_audit, file.filename, len(readings), spike_count, total_kwh
    )

    return {
        "filename": file.filename,
        "total_readings": len(readings),
        "total_kwh": total_kwh,
        "peak_limit_kwh": peak_kwh_limit,
        "spike_count": spike_count,
    }
