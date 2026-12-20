import sqlite3
import json

DB_NAME = "routes.db"


def init_db():
    """Database aur routes table create karta hai (agar pehle se na ho)."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_distance_km REAL NOT NULL,
            stops_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_route(optimized_order: list, total_distance_km: float) -> int:
    """Optimized route ko database mein save karta hai aur uski ID return karta hai."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO routes (total_distance_km, stops_json) VALUES (?, ?)",
        (total_distance_km, json.dumps(optimized_order)),
    )
    route_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return route_id


def get_recent_routes(limit: int = 10) -> list:
    """Latest saved routes database se nikaalta hai."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, total_distance_km, stops_json, created_at FROM routes ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "total_distance_km": row["total_distance_km"],
            "optimized_order": json.loads(row["stops_json"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]