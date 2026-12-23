import os  
import  pymssql  
from dotenv import load_dotenv  

load_dotenv()

def get_db () : 
    conn  = pymssql.connect ( 
        server=os.getenv("DB_SERVER")  , 
        port=os.getenv("DB_PORT" , 1433)  , 
        user= os.getenv("DB_USER") , 
        password=os.getenv("DB_PASSWORD") , 
        database= os.getenv("DB_NAME")
    )
    try : 
        yield  
    finally : 
        conn.close()