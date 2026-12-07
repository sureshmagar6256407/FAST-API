from fastapi import  APIRouter  

router   = APIRouter(
    prefix="/workouts"     ,
    tags=["/Workouts"]
)

@router.get("/list")
def get_workouts_list () : 
    return {"workouts": ["Running", "Cycling", "Pushups"]}   


@router.post("/calories")
def post_calories (minutes:int) : 
    return { 
        "minues" : minutes , 
        "estimated_kcl" : minutes * 8
    }
