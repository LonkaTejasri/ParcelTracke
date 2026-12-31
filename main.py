

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
import uuid
import json

from database import create_table, get_connection

app = FastAPI(title="ParcelTrack API")

create_table()


class Shipment(BaseModel):
    customer_name: str
    destination: str
    package_description: str


class StatusUpdate(BaseModel):
    status: Literal[
        "Shipped",
        "In Transit",
        "Out for Delivery",
        "Delivered"
    ]


@app.get("/")
def home():
    return {
        "message": "Welcome to ParcelTrack",
        "project": "Shipment Tracking System"
    }


# Create shipment and save it in SQLite
@app.post("/shipments")
def create_shipment(shipment: Shipment):

    tracking_id = "PT" + str(uuid.uuid4())[:8].upper()
    history = ["Order Created"]

    connection = get_connection()

    connection.execute("""
        INSERT INTO shipments
        (tracking_id, customer_name, destination,
         package_description, status, history)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        tracking_id,
        shipment.customer_name,
        shipment.destination,
        shipment.package_description,
        "Order Created",
        json.dumps(history)
    ))

    connection.commit()
    connection.close()

    return {
        "tracking_id": tracking_id,
        "customer_name": shipment.customer_name,
        "destination": shipment.destination,
        "package_description": shipment.package_description,
        "status": "Order Created",
        "history": history
    }


# Retrieve shipment from SQLite
@app.get("/shipments/{tracking_id}")
def track_shipment(tracking_id: str):

    connection = get_connection()

    shipment = connection.execute(
        "SELECT * FROM shipments WHERE tracking_id = ?",
        (tracking_id,)
    ).fetchone()

    connection.close()

    if shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    result = dict(shipment)
    result["history"] = json.loads(result["history"])

    return result


# Update shipment status in SQLite
@app.put("/shipments/{tracking_id}/status")
def update_shipment_status(
    tracking_id: str,
    update: StatusUpdate
):

    connection = get_connection()

    shipment = connection.execute(
        "SELECT * FROM shipments WHERE tracking_id = ?",
        (tracking_id,)
    ).fetchone()

    if shipment is None:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    history = json.loads(shipment["history"])

    if shipment["status"] != update.status:

        history.append(update.status)

        connection.execute("""
            UPDATE shipments
            SET status = ?, history = ?
            WHERE tracking_id = ?
        """, (
            update.status,
            json.dumps(history),
            tracking_id
        ))

        connection.commit()

    connection.close()

    return {
        "message": "Shipment status updated successfully",
        "tracking_id": tracking_id,
        "status": update.status,
        "history": history
    }

# Get all shipments
@app.get("/shipments")
def get_all_shipments():
    connection = get_connection()

    shipments = connection.execute(
        "SELECT * FROM shipments"
    ).fetchall()

    connection.close()

    result = []

    for shipment in shipments:
        item = dict(shipment)
        item["history"] = json.loads(item["history"])
        result.append(item)

    return result
