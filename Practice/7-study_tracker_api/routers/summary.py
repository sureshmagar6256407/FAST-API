from fastapi import APIRouter, HTTPException
from data.database import get_db

router = APIRouter(
    prefix="/summary",
    tags=["Summary"],
)

@router.get("")
@router.get("/", include_in_schema=False)
def summary():
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) AS total FROM tasks")
            total = cursor.fetchone()["total"]

            cursor.execute("SELECT COUNT(*) AS completed FROM tasks WHERE done = 1")
            completed = cursor.fetchone()["completed"]


            cursor.execute("SELECT COUNT(*) AS pending FROM tasks WHERE done = 0")
            pending = cursor.fetchone()["pending"]


            cursor.execute("SELECT COUNT(*) AS total_logs FROM study_logs")
            total_logs = cursor.fetchone()["total_logs"]

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "total_logs": total_logs,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()
