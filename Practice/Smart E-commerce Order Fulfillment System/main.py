from fastapi import FastAPI  


class SmartOrder : 
    def __init__(self):
        self.payments = {} 
        self.shipments = {}  
        self.API_KEYS = {
            "admin-secret-123": "admin",
            "warehouse-secret-456": "warehouse",
            "delivery-secret-789": "delivery"
        }  

        self.products = {
            101: {
                "name": "Laptop",
                "price": 85000,
                "stock": 10,
                "category": "Electronics"
            },
            102: {
                "name": "Keyboard",
                "price": 2500,
                "stock": 25,
                "category": "Accessories"
            },
            103: {
                "name": "Monitor",
                "price": 18000,
                "stock": 8,
                "category": "Electronics"
            }
        }