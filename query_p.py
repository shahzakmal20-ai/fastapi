from fastapi import FastAPI
##QUERY PARAMETER

app = FastAPI()

all_customers = [
    {"customer_id": 101, "customer_name": "John Doe", "age": 30, "email": "john.doe@example.com", "city": "New York", "risk": "low"},
    {"customer_id": 102, "customer_name": "Jane Smith", "age": 25, "email": "jane.smith@example.com", "city": "Los Angeles", "risk": "medium"},
    {"customer_id": 103, "customer_name": "Alice Johnson", "age": 28, "email": "alice.johnson@example.com", "city": "Chicago", "risk": "high"},
    {"customer_id": 104, "customer_name": "Bob Brown", "age": 35, "email": "bob.brown@example.com", "city": "Houston", "risk": "high"},
    {"customer_id": 105, "customer_name": "Charlie Davis", "age": 32, "email": "charlie.davis@example.com", "city": "Los Angeles", "risk": "medium"}

]

@app.get("/customerss")
def get_customers(name: str = None, age: int = None):
    return {"name": name, "age": age}

@app.get("/customers")
def get_customers(city: str, risk: str, limit: int = 10):
    filtered_customers = [
        customer for customer in all_customers
        if (city is None or customer["city"] == city) and (risk is None or customer["risk"] == risk)
    ]
    filtered_customers = filtered_customers[:limit]

    return {"city": city, "risk": risk, "customers": filtered_customers}






















#====