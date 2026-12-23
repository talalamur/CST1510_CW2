"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open the database and seed records from raw.csv if the table is missing."""
    path.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(path)

    records_table = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = ?",
        ("records",),
    ).fetchone()
    csv_path = path.parent / "raw.csv"

    if records_table is None and csv_path.exists():
        pd.read_csv(csv_path).to_sql("records", conn, index=False)

    return conn
