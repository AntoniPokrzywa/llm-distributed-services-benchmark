from fastapi import FastAPI
import httpx

app = FastAPI()
INVENTORY_SERVICE_URL = "http://inventory-service:8000"
PAYMENT_SERVICE_URL = "http://payment-service:8000"

@app.get("/health")
def health_check():
    return {"status": "Order Service is healthy"}

@app.post("/order")
def create_order(order: dict):
    # Reserve items in inventory
    inventory_response = httpx.post(f"{INVENTORY_SERVICE_URL}/reserve", json=order["items"])
    if inventory_response.status_code != 200:
        return {"error": "Failed to reserve items"}, 400

    # Process payment
    payment_response = httpx.post(f"{PAYMENT_SERVICE_URL}/pay", json=order["payment"])
    if payment_response.status_code != 200:
        return {"error": "Payment failed"}, 400

    return {"message": "Order created successfully"}

