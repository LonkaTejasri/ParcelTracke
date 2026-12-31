# ParcelTrack – Shipment Tracking System

## About the Project
ParcelTrack is a shipment tracking application developed
using Python, FastAPI, SQLite and Streamlit.

It allows users to create shipments, track packages,
update delivery statuses and view shipment statistics.

## Technologies Used
- Python
- FastAPI
- SQLite
- Streamlit
- REST API

## Features
- Create new shipments
- Generate unique tracking IDs
- Track shipments using tracking IDs
- Update shipment delivery status
- Store shipment information in SQLite
- Maintain shipment status history
- View shipment statistics and records

## Shipment Status
1. Order Created
2. Shipped
3. In Transit
4. Out for Delivery
5. Delivered

## Project Structure
- main.py – FastAPI backend
- database.py – SQLite database operations
- dashboard.py – Streamlit dashboard
- requirements.txt – Project dependencies

## Installation

Install dependencies:

pip install -r requirements.txt

## Run the Application

Start the FastAPI server:

python -m uvicorn main:app --reload --port 8000

Open another terminal and run:

python -m streamlit run dashboard.py

## API Documentation

http://127.0.0.1:8000/docs

## Dashboard

http://localhost:8501

## Developed By
Tejasri
## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Shipment Tracking
![Shipment Tracking](screenshots/tracking.png)

### Shipment Management
![Shipment Management](screenshots/shippments.png)