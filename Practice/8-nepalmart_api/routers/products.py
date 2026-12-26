from fastapi import APIRouter , BackgroundTasks ,HTTPException, File , UploadFile   
import os 
import pathlib   
import uuid  

from services.product_service import list_products , create_product  ,adjust_stock ,attach_proof_path
from services.invoice_service import write_audit_log
from models.product import ProductCreate ,ProductStockUpdate 

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/")
def get_all_products(): 
    try : 
        return list_products() 
    except Exception as e : 
        raise HTTPException ( 
            status_code= 500 , detail=str(e)
        )
    


@router.post("/",status_code=201)
def new_product(payload:ProductCreate ,background_tasks : BackgroundTasks) :  
    try : 
        create = create_product(payload) 
        background_tasks.add_task(write_audit_log ,
                                  "Product" , 
                                  create["id"] ,
                                  "created" ,
                                  f"product {create['name']}    created")  
        return create  

    except Exception as e : 
        raise HTTPException (status_code=500 , detail=str(e))




@router.patch("/{product_id}/stock")
def update_stock(
    product_id: int,
    payload: ProductStockUpdate,
    background_tasks: BackgroundTasks,
):
    try:
        updated_product = adjust_stock(product_id, payload)
        background_tasks.add_task(
            write_audit_log,
            "product",
            product_id,
            "stock_updated",
            f"Stock adjusted by {payload}",
        )
        return updated_product
    except ValueError as e:
        error_msg = str(e).lower()
        if "not found" in error_msg:
            raise HTTPException(status_code=404, detail=str(e))
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))




@router.post("/{product_id}/proof")
def upload_product_proof(
    product_id: int,
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
):
    try:
        if not file.filename or not file.filename.lower().endswith((".png", ".jpg", ".jpeg", ".pdf")):
            raise HTTPException(
                status_code=400,
                detail="Only .png, .jpg, .jpeg, or .pdf files are allowed",
            )

        os.makedirs("uploads/products", exist_ok=True)
        saved_path = f"uploads/products/{uuid.uuid4()}_{file.filename}"

        with open(saved_path, "wb") as f:
            f.write(file.file.read())

        update_product = attach_proof_path(product_id, saved_path)
        background_tasks.add_task(
            write_audit_log,
            "product",
            product_id,
            "proof_uploaded",
            saved_path,
        )

        return update_product

    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
