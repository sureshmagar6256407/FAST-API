from data.database import get_db
from models.task import TaskCreate ,TaskUpdate    
import httpx 


def list_tasks():
    conn = get_db()

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM tasks")
            return cursor.fetchall()
    finally:
        conn.close()


def get_task_by_id(task_id: int):
    conn = get_db()

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
            return cursor.fetchone()
    finally:
        conn.close()



def create_task_db (payload : TaskCreate): 
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            querry  =  "INSERT INTO tasks(title,subject) OUTPUT INSERTED.* VALUES (%s , %s)"  
            cursor.execute(querry ,(payload.title , payload.subject))
            new_item = cursor.fetchone()
            conn.commit()
            return new_item  
    except Exception: 
        conn.rollback()
        raise 

    finally : 
        conn.close()


def  update_task_done_db (task_id : int  , payload : TaskUpdate) : 
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("UPDATE tasks SET done =%s OUTPUT INSERTED.* WHERE id=%s",(payload.done ,task_id,)) 
            task = cursor.fetchone()

            if not task : 
                raise ValueError ( 
                    f"with {task_id} Task not found"
                )
            conn.commit()
            return task
            
    except Exception: 
        conn.rollback()
        raise  
    finally : 
        conn.close()


def delete_task_db(task_id: int):  
    conn  = get_db ()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("DELETE FROM tasks WHERE id =%s" ,(task_id,))
            delete_count = cursor.rowcount 
            conn.commit()
            return delete_count > 0

    except Exception : 
        conn.rollback()
        raise  
    finally : 
        conn.close()



def log_study_event_db(task_id: int | None, message: str):  
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            query  =("INSERT INTO study_logs(task_id , message) VALUES (%s,%s)")   
            cursor.execute(query , (task_id , message))   
            conn.commit()  

    except Exception : 
        conn.rollback()
        raise 

    finally : 
        conn.close()


async def fetch_study_quote() : 
    url  = "https://dummyjson.com/quotes/1"
    async with httpx.AsyncClient(timeout=15.0) as client :    
        response  = await client.get(url)
        data  = response.json()  
        return  { 
            "quote" : data["quote"] , 
            "author" : data["author"]
        }

