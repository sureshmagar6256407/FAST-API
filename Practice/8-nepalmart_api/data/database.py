import os 
import pymssql 
from dotenv import load_dotenv   

load_dotenv()

def get_db() : 
    conn  = pymssql.connect  ( 
        server= os.getenv("DB_SERVER") , 
        port= int (os.getenv("BB_PORT" ,1433)) , 
        user= os.getenv("DB_NAME") , 
        password=os.getenv("DB_PASSWORD") , 
        database= os.getenv("DB_NAME")  ,
        as_dict= True
    )  
    return conn  
