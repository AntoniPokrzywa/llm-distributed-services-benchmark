from fastapi import FastAPI


app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "Payment Service is healthy"}

@app.post("/pay")
def process_payment(payment: dict):
    # Simulate payment processing
    if not payment.get("valid", True):
        return {"error": "Invalid payment details"}, 400

    # Publish payment event to message broker (simulated)
    print("Payment complete event published to message broker")

    return {"message": "Payment processed successfully"}

