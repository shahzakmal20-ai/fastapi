from fastapi import FastAPI;

app = FastAPI();

@app.get("/")
def home():
    return {"message": "Hello, World!. This is my first api application using FastAPI."}

#HOW TO SEND DATA TO THE API USING QUERY PARAMETERS
@app.get("/customer")
def get_customer(customer_id: int, customer_name: str):
    return {"customer_id": customer_id, "customer": customer_name, "age": 30, "email": "john.doe@example.com"}

@app.post("/customers")
def create_customer(customer: dict):
    return {"message": "Customer created successfully.", "customer": customer}


@app.get("/customers/{customer_id}")
def get_customer_by_id(customer_id: int):
    # Placeholder logic - replace with actual customer retrieval logic
    return {"customer_id": customer_id, "customer_name": "John Doe", "age": 30, "email": "john.doe@example.com"}








# @app.get("/about")
# def about():
#     return {"message": "This is a simple FastAPI application demonstrating basic routing.", "author": "John Doe", "version": "1.0.0"}

# @app.get("/contact")
# def contact():
#     return {"message": "You can contact me at this email: example@gmail.com."}
