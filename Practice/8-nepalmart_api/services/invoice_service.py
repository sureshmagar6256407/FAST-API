from  models.invoice import  InvoiceCreate  , InvoiceStatusUpdate 
from  data.database import get_db  
from services.product_service import adjust_stock

def create_invoice(payload: InvoiceCreate) :   
    conn  = get_db()

    try : 
        with conn.cursor() as cursor : 
            cursor.execute("SELECT unit_price , stock_quantity FROM products WHERE =%s",(payload.product_id ,))  

            product = cursor.fetchone()  

            if not product : 
                raise ValueError (f"Product with id {payload.product_id} not found") 


            if product["stock_quantity"] < payload.quantity : 
                raise ValueError("Insufficient stock available") 

            total_amount  = float(product["unit_price"]) * payload.quantity  

            querry  = "INSERT INTO invoices (customer_name , product_id , quantity,total_amount) OUTPUT INSERTED.* VALUES (%s,%s ,%s,%s)"  
            cursor.execute(querry , (payload.customer_name , payload.product_id , payload.quantity , total_amount))
            new_invoice = cursor.fetchone()

            cursor.execute("UPDATES products SET  stock_quantity = stock_quantity -%s WHERE id =%s" ,payload.quantity , payload.product_id)

        conn.commit()
        return new_invoice  

    except Exception : 
        conn.rollback()
        raise  
    finally : 
        conn.close()




def list_invoices() : 
    conn  = get_db()

    try : 
        with conn.cursor() as curosr : 
            curosr.execute("SELECT * FROM invoices")
            return curosr.fetchall()

    finally : 
        conn.close()  


def update_invoice_status(invoice_id : int, payload: InvoiceStatusUpdate) :   
    conn = get_db()

    try :  
        with conn.cursor() as cursor : 
            cursor.execute("SELECT product_id , quantity, status FROM invoices WHERE id =%s" ,(invoice_id , ))  

            invoice  = cursor.fetchone()
            if not  invoice : 
                raise ValueError ("Invoice not found")

            cursor.execute("UPDATE invoices SET status =%s OUTPUT INSERTED.* WHERE id = %s" , (payload.status , invoice_id))
            update_invoice  = cursor.fetchone()  



        conn.commit()  
        if payload.status  == "cancelled" and invoice["status"]!= "cancelled" : 
            adjust_stock(invoice["product_id"], + invoice["quantity"])

        return update_invoice   

    except Exception : 
        conn.rollback()
        raise 
    finally : 
        conn.close()

            

def write_audit_log(entity : str, entity_id:int, action:str, detail:str) : 
    conn  =get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("INSERT INTO audit_logs(entity , entity_id ,action ,detail) OUTPUT INSERTED.* VALUES (%s , %s , %s ,%s)" , (entity ,entity_id ,action ,detail))

            log = cursor.fetchone()

        conn.commit()
        return log  

    except Exception: 
        conn.rollback()
        raise 
    finally : 
        conn.close()
        