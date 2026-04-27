from fastapi import FastAPI
import httpx

ORDER_SERVICE_URL = "http://order-service:8000"

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "API Gateway is healthy"}

@app.get("/order/{order_id}")
def get_order(order_id: int):
    response = httpx.get(f"{ORDER_SERVICE_URL}/order/{order_id}")
    return response.json()

@app.post("/order")
def create_order(order: dict):
    response = httpx.post(f"{ORDER_SERVICE_URL}/order", json=order)
    return response.json()

