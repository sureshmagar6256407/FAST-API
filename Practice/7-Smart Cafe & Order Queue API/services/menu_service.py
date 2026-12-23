from data.database import get_db 
from models.order import MenuItemCreate  

def get_all_menu_items()-> list[dict] : 
    conn  =get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("SELECT * FROM menu_items")
            return cursor.fetchall()
    finally : 
        conn.close()


def create_menu_item(payload:MenuItemCreate) -> dict : 
    conn = get_db()
    try : 
        with conn.cursor() as cursor : 
            query    = "INSERT INTO menu_items (name, price , stock) OUTPUT INSERTED.* VALUE (%s  , %s , %s )"  
            cursor.execute(query , (payload.name , payload.price  , payload.stock))  
            new_item = cursor.fetchone()
        conn.commit()  
        return new_item  
    except Exception : 
        conn.rollback()
    finally : 
        conn.close()

def has_enough_stock (item_id : int , qty : int) ->  bool : 
    conn  = get_db ()
    try  : 
        with conn.cursor() as cursor : 
            cursor.execute("SELECCT stock FROM menu_items WHERE id = %s" ,(item_id))
            item  = cursor.fetchone()
            if not item : 
                return False  
            return item["stock"] >= qty  
    finally : 
        conn.close()

def adjust_stock (item_id : int , delta : int) -> None : 
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute ("UPDATE menu_items SET stock = stock + %s WHERE id = %s" , (delta , item_id))
        conn.commit()
    except Exception   : 
        conn.rollback()
    finally : 
        conn.close()