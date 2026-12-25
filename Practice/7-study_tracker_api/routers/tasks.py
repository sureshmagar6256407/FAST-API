from fastapi import APIRouter  , HTTPException , BackgroundTasks
from services.task_service import list_tasks , get_task_by_id ,create_task_db ,log_study_event_db   , update_task_done_db ,delete_task_db ,fetch_study_quote
from models.task import TaskCreate ,TaskUpdate
router  = APIRouter ( 
    prefix="/tasks" , 
    tags=["Tasks"]
)



@router.get("/")
def get_list_tasks() : 
    return list_tasks()




@router.post("/" , status_code= 201)
def create_task(payload: TaskCreate, background_tasks: BackgroundTasks):  
    try : 
        post_task = create_task_db(payload)
        background_tasks.add_task(log_study_event_db ,post_task["id"] ,f"Task '{post_task['title']}' created")
        return post_task  
    except Exception as e : 
        raise HTTPException (status_code=500,detail=str(e))



@router.get("/quote/daily")  
async def studey_quote() : 
    try : 
        return await fetch_study_quote()
    except Exception as e : 
        raise HTTPException(status_code=502, detail=f"Failed to fetch daily quote: {e}")


        
@router.get("/{task_id}")
def by_id_task(task_id: int): 
    by_id   = get_task_by_id(task_id)  

    if not by_id : 
        raise HTTPException ( 
            status_code= 404 ,  
            detail= f"with {task_id} not found"
        )
    return by_id


@router.patch("/{task_id}")
def update_task (task_id : int, payload:TaskUpdate ,background_tasks : BackgroundTasks) : 
    try : 
        task  = update_task_done_db(task_id ,payload)  
        background_tasks.add_task(log_study_event_db,
                                  task["id"] , 
                                  f"Task #{task_id} done status updated to {task['done']}")
        return task   
     
    except ValueError as e : 
        raise HTTPException(status_code=404, detail=str(e))

    except Exception as e : 
        raise HTTPException ( 
            status_code=500 , detail=str(e)
        )


@router.delete("/{task_id}")
def remove (task_id : int  , background_tasks: BackgroundTasks ): 
    try  : 
        rm   = delete_task_db(task_id)

        if not rm  : 
            raise HTTPException ( 
                status_code=404 , detail= f"with {task_id} not found"
            )
        background_tasks.add_task(log_study_event_db, None, f"Task #{task_id} deleted")
        return {"message": f"Task #{task_id} deleted successfully"}

    except HTTPException :  
        raise


    except Exception as e : 
        raise HTTPException (status_code=500, detail=str(e))

