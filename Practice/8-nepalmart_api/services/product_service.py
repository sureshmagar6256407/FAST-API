from data.database import get_db  
from  models.product import ProductCreate , ProductStockUpdate    


def list_products() : 
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("SELECT * FROM products ")
            return cursor.fetchall()

    finally : 
        conn.close()


def  get_product(product_id : int) : 
    conn  = get_db() 

    try : 
        with conn.cursor() as cursor : 
            querry  = "SELECT * FROM products WHERE id =%s"
            cursor.execute(querry ,(product_id ,))
            product = cursor.fetchone()     

            if not product : 
                raise ValueError (f"with {product_id} not found")
            
            return product   

    finally : 
        conn.close()  


def create_product(payload: ProductCreate) : 
    conn  = get_db()

    try :  
        with conn.cursor() as cursor : 
            querry  = "INSERT INTO products (name , sku , unit_price , stock_quantity) OUTPUT INSERTED.* VALUES (%s ,%s ,%s ,%s)"
            cursor.execute(querry, (payload.name , payload.sku , payload.unit_price , payload.stock_quantity))
            product = cursor.fetchone()

        conn.commit() 
        return product 

    except Exception : 
        conn.rollback()
        raise  
    finally : 
        conn.close()


def adjust_stock(product_id:int , payload: ProductStockUpdate) : 
    conn  = get_db()

    try  : 
        with conn.cursor() as cursor : 
           
            cursor.execute( "SELECT stock_quantity FROM products WHERE id = %s" , (product_id , ))
            product  = cursor.fetchone() 

            if not product : 
                raise ValueError (f"product with id {product_id} not found")   

            if product["stock_quantity"] + payload.delta_qty < 0 : 
                raise ValueError ("Insufficient stock")

            querry   = "UPDATE products SET stock_quantity = stock_quantity + %s OUTPUT INSERTED.* WHERE id =%s"  

            cursor.execute (querry , (payload.delta_qty , product_id))
            update_product = cursor.fetchone()

        conn.commit()
        return update_product

            
    except Exception : 
        conn.rollback()
        raise  

    finally  : 
        conn.close()


def attach_proof_path(product_id :int, file_path) :   
    conn  =get_db()

    try : 
        with conn.cursor() as cursor :  
            querry  = "UPDATE products SET proof_path =%s OUTPUT INSERTED.* WHERE id =%s"
            cursor.execute(querry , (file_path , product_id))
            update_product = cursor.fetchone()  

            if not update_product : 
                raise ValueError ("Product not found")

        conn.commit()
        return update_product 

    except Exception : 
        conn.rollback()
        raise  
    finally : 
        conn.close()
