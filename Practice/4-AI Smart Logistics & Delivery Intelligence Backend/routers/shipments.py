from fastapi import APIRouter     , Security   , HTTPException , BackgroundTasks , File , UploadFile
from fastapi.security import APIKeyHeader  


router  = APIRouter ( 
    prefix="/shipments" , 
    tags=["Shipments AI"]

)


api_key_heaers  = APIKeyHeader (name="X-Logistics-Key")  

def check_pw (user_pw : str = Security(api_key_heaers)) : 
    if user_pw != "express-secret-2026" : 
        raise HTTPException ( 
            status_code= 403 , 
            detail="Password is incorrect"
        )
    return user_pw


def archive_shipment_audit(filename: str, total_parcels: int, heavy_count: int) : 
    with open("shipment_audit.log" , "a") as f : 
        f.write (f"File: {filename} | Total: {total_parcels} | Overweight: {heavy_count}\n")
    print(f"the data saved on shipment_audit.log file")  

@router.post("/analyze-manifest",dependencies=[Security(check_pw)])
async def analyze_manifest (background_task : BackgroundTasks , file : UploadFile = File(...)) : 
    if not file.filename.lower().endswith(".csv") : 
        raise HTTPException ( 
            status_code=400 , detail= "ONLY CSV FILE"
        )

    content  = await file.read()
    lines  = content.decode("utf-8").splitlines()

    list_Kg  = []

    for line in lines :  
        if line.strip() :   
            f   = float(line.strip())
            list_Kg.append(f)   

    av  = 25.0  
    max_weight   =  [ 
        m  for m  in list_Kg 
        if m > av
    ]    

    background_task.add_task(archive_shipment_audit , file.filename , len(list_Kg) , len(max_weight))
    return {"filename": file.filename, "total_parcels": len(list_Kg), "overweight_limit_kg": av, "overweight_parcels": len(max_weight)}
    

