from fastapi import APIRouter
from fastapi import Security , HTTPException  , File , UploadFile ,BackgroundTasks 
from fastapi.security import APIKeyHeader   

router = APIRouter(
    prefix="/triage",
    tags=["Triage"]
)  

api_key_headers  = APIKeyHeader(name="X-Clinic-Key")
def check_pw  (user_pw : str  = Security(api_key_headers)) : 
    if user_pw != "clinic-key-2026"  : 
        raise HTTPException ( 
            status_code= 403 , 
            detail= "The password is wrong"
        )  
    return user_pw

def log_triage(filename:str , fever_cases : int)  : 
    with open ("triage_audit.log" , "a") as f: 
        f.write(f"File: {filename} | High Fever Cases: {fever_cases}\n") 
    print("file name high fever cases save on triage audit.log file")

@router.post("/fever-check" , dependencies=[Security(check_pw)])  
async def fever_check (background_task:BackgroundTasks ,file : UploadFile = File(...)) : 
    if not file.filename.lower().endswith(".csv") : 
        raise HTTPException ( 
            status_code= 400 , 
            detail= "Insure that the file is CSV"
        )

    content  = await file.read()
    lines  = content.decode("utf-8").splitlines()      

    fever_limit  = 38.5      
    high_fever_temp  =   [ 
        float(line.strip)
        for line  in lines  
        if line.strip() and float(line.strip() > fever_limit)
        
    ]

    fever_cases  = len(high_fever_temp )
    background_task.add_task(log_triage , file.filename , fever_cases)
    return {"filename": file.filename, "fever_limit": fever_limit, "high_fever_cases": fever_cases}




    

