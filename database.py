import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "trips.db"

def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT, destination TEXT NOT NULL, days INTEGER,
            budget REAL, interests TEXT, travel_style TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

def save_trip(source, destination, days, budget, interests, travel_style):
    with connect() as con:
        cur = con.execute(
            "INSERT INTO trips (source,destination,days,budget,interests,travel_style) VALUES (?,?,?,?,?,?)",
            (source, destination, days, budget, interests, travel_style)
        )
        return cur.lastrowid

def get_trips():
    with connect() as con:
        return con.execute("SELECT * FROM trips ORDER BY id DESC").fetchall()
