from data.database import get_db
from models.task import TaskCreate ,TaskUpdate  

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
    conn  = get_db  
    try : 
        with conn.cursor() as cursor : 
            querry  =  "INSERT INTO tasks(title,subject) OUTPUT INSETED.* VALUES (%s , %s)"  
            cursor.execute(querry ,(payload.title , payload.subject))
            new_item = cursor.fetchone()
            return new_item  
    except : 
        conn.rollback()
        raise 

    finally : 
        conn.close()


def 