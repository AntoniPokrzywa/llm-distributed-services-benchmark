import os

import psycopg2
from fastapi import FastAPI, HTTPException

app = FastAPI()

DB_HOST = os.getenv("INVENTORY_DB_HOST", "inventory-postgres")
DB_PORT = int(os.getenv("INVENTORY_DB_PORT", "5432"))
DB_NAME = os.getenv("INVENTORY_DB_NAME", "inventory")
DB_USER = os.getenv("INVENTORY_DB_USER", "inventory")
DB_PASSWORD = os.getenv("INVENTORY_DB_PASSWORD", "inventory")


def get_connection() -> psycopg2.extensions.connection:
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=5,
    )


@app.on_event("startup")
def init_db() -> None:
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS inventory (
                        item_id TEXT PRIMARY KEY,
                        quantity INTEGER NOT NULL
                    )
                    """
                )
    except psycopg2.Error as exc:
        print(f"Database init failed: {exc}")

@app.get("/health")
def health_check():
    return {"status": "Inventory Service is healthy"}

@app.post("/seed")
def seed_items(items: dict):
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                for item_id, quantity in items.items():
                    cursor.execute(
                        """
                        INSERT INTO inventory (item_id, quantity)
                        VALUES (%s, %s)
                        ON CONFLICT (item_id) DO UPDATE SET quantity = EXCLUDED.quantity
                        """,
                        (str(item_id), int(quantity)),
                    )
        return {"message": "Inventory seeded successfully"}
    except psycopg2.Error:
        raise HTTPException(status_code=503, detail="Inventory database unavailable")

@app.post("/reserve")
def reserve_items(items: dict):
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                for item_id, quantity in items.items():
                    cursor.execute(
                        "SELECT quantity FROM inventory WHERE item_id = %s FOR UPDATE",
                        (str(item_id),),
                    )
                    row = cursor.fetchone()
                    available = row[0] if row else 0
                    if available < quantity:
                        raise HTTPException(
                            status_code=400,
                            detail=f"Insufficient stock for item {item_id}",
                        )
                    cursor.execute(
                        "UPDATE inventory SET quantity = quantity - %s WHERE item_id = %s",
                        (int(quantity), str(item_id)),
                    )
        return {"message": "Items reserved successfully"}
    except psycopg2.Error:
        raise HTTPException(status_code=503, detail="Inventory database unavailable")

