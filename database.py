import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("parceltrack.db")

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS shipments (
            tracking_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            destination TEXT NOT NULL,
            package_description TEXT NOT NULL,
            status TEXT NOT NULL,
            history TEXT NOT NULL DEFAULT '[]'
        )
    """)

    columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(shipments)"
        ).fetchall()
    ]

    if "history" not in columns:
        connection.execute("""
            ALTER TABLE shipments
            ADD COLUMN history TEXT NOT NULL DEFAULT '[]'
        """)

    connection.commit()
    connection.close()