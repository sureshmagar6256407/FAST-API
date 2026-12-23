
import httpx
from data.database import get_db
from services.menu_service import adjust_stock
from models.order import OrderCreate  
from data.database import get_db  

def calc_total(item_id: int, qty: int) -> float : 
    conn  = get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute("SELECT price FROM menu_items WHERE id =%s"  , (item_id))  
            item = cursor.fetchone()
            if not item : 
                raise ValueError ( 
                    "menu item not found"
                ) 
            return float(item["price"]) * qty  
    finally : 
        conn.close()


def create_order_in_db (payload : OrderCreate) ->dict: 
    conn = get_db()
    try : 
        with conn.cursor() as cursor : 
            cursor.execute(
                "SELECT price, stock FROM menu_items WHERE id = %s" , (payload.item_id),
            )
            item  = cursor.fetchone()
            if not item : 
                raise ValueError ("menu item not found") 

            if item["stock"]  < payload.quantity : 
                raise ValueError["not enough stock"]

            total_price = float(item["price"]) * payload.quantity  

            query   ="INSERT INTO orders (customer_name , item_id ,quantity , total_price) OUTPUT INSERTED.* VALUES (%s , %s,%s ,%s)"
            cursor.execute(query ,payload.customer_name , payload.item_id ,payload.quantity , total_price)
            new_order = cursor.fetchone()
            cursor.execute("UPDATE menu_items SET stock = stock -%s WHERE id = %s ," ,(payload.quantity ,payload.item_id)) 
            conn.commit()
            return new_order  
    except Exception : 
        conn.rollback()
        raise 
    finally : 
        conn.close()




def list_orders_from_db() -> list[dict]:
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM orders")
            return cursor.fetchall()
    finally:
        conn.close()



def update_order_status_in_db(order_id: int, status: str) -> dict:
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT item_id, quantity, status FROM orders WHERE id = %s", (order_id,))
            order = cursor.fetchone()
            if not order:
                raise ValueError("Order bhetiena")

            query = "UPDATE orders SET status = %s OUTPUT INSERTED.* WHERE id = %s"
            cursor.execute(query, (status, order_id))
            updated_order = cursor.fetchone()

        conn.commit()

        if status == "cancelled" and order["status"] != "cancelled":
            adjust_stock(order["item_id"], +order["quantity"])

        return updated_order
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def write_order_log_db(order_id: int | None, message: str) -> None:
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            query = "INSERT INTO order_logs (order_id, message) VALUES (%s, %s)"
            cursor.execute(query, (order_id, message))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

async def fetch_coffee_fact() -> dict:
    async with httpx.AsyncClient() as client:
        res = await client.get("https://dummyjson.com")
        data = res.json()
        return {"quote": data["quote"], "author": data["author"]}
