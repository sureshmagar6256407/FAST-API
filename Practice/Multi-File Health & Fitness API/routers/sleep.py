from fastapi import APIRouter  

router  = APIRouter(
    prefix="/sleep" , 
    tags=["/Sleep Tracker"]
)

@router.get("/goal")
def get_goal () : 
    return { 
        "recommended_hours" : 8 
    }