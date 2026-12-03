import sqlite3
from pathlib import Path


def get_connection():
    database_path = Path(__file__).resolve().with_name("taxi_management.db")
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection