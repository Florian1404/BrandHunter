import os
import sqlite3
from pathlib import Path
from typing import Iterable

DB_PATH = Path(os.getenv("BRANDHUNTER_DB", "/app/app/data/brandhunter.db"))
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "data" / "schema.sql"

def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con

def init_db() -> None:
    with connect() as con:
        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        con.executescript(schema)
        seed_defaults(con)

def get_or_create(con: sqlite3.Connection, table: str, name: str) -> int:
    name = name.strip()
    row = con.execute(f"SELECT id FROM {table} WHERE name = ?", (name,)).fetchone()
    if row:
        return int(row["id"])
    cur = con.execute(f"INSERT INTO {table} (name) VALUES (?)", (name,))
    return int(cur.lastrowid)

def seed_defaults(con: sqlite3.Connection) -> None:
    for item in ["orientation", "trust", "connection", "clarity", "order", "precision", "mythology", "craft", "technology", "physics"]:
        get_or_create(con, "categories", item)
    for item in ["trust", "safety", "clarity", "stability", "precision", "energy", "warmth", "innovation"]:
        get_or_create(con, "emotions", item)
    for word, reason in [
        ("pimmel", "troll word"),
        ("zipfel", "puberty joke"),
        ("nazi", "political extremist"),
        ("herpes", "disease"),
        ("syph", "disease"),
        ("meth", "drug reference"),
    ]:
        con.execute("INSERT OR IGNORE INTO blacklist (word, reason) VALUES (?, ?)", (word, reason))
