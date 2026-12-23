from fastapi import FastAPI

app = FastAPI()


customer_data = {
    1: {"customer_name": "John Doe", "age": 30, "email": "john.doe@example.com"},
    2: {"customer_name": "Jane Smith", "age": 25, "email": "jane.smith@example.com"},
    3: {"customer_name": "Alice Johnson", "age": 28, "email": "alice.johnson@example.com"}
}
                            
@app.get("/customer/{customer_id}")
def get_customer_by_id(customer_id: int):
    # Placeholder logic - replace with actual customer retrieval logic
    if customer_id not in customer_data:
        return {"error": f"Customer {customer_id} not found."}
    profile = customer_data[customer_id]
    return {"customer_id": customer_id, "customer_name": profile["customer_name"], "age": profile["age"], "email": profile["email"]}



@app.get("/models/{model_name}/customers/{customer_id}")
def get_customer_model(model_name: str, customer_id: int):
    # Placeholder logic - replace with actual model and customer retrieval logic
    if customer_id not in customer_data:
        return {"error": f"Customer {customer_id} not found."}
    profile = customer_data[customer_id]
    return {"model_name": model_name, "customer_id": customer_id, "customer_name": profile["customer_name"], "age": profile["age"], "email": profile["email"]}

#QUERY PARAMETER
@app.get("/customers/")
def get_customers(name: str = None, age: int = None):
    return {"name": name, "age": age}