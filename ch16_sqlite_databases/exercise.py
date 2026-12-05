"""
Chapter 16: SQLite Databases
Section: sqlite3 Tables, Parameterized Inserts, SELECT, UPDATE & DELETE
Exercise: Create a STRICT table, insert parameterized rows, and query with WHERE.
"""

import sqlite3


def run_exercise() -> None:
    conn = sqlite3.connect(":memory:", isolation_level=None)
    try:
        conn.execute("CREATE TABLE cats (name TEXT NOT NULL, weight_kg REAL) STRICT")
        conn.executemany("INSERT INTO cats VALUES (?, ?)", [("Zophie", 5.6), ("Pooka", 4.4)])
        rows = conn.execute("SELECT name, weight_kg FROM cats WHERE weight_kg >= ? ORDER BY name", (4.0,)).fetchall()
        print("Matching rows:", rows)
    finally:
        conn.close()


if __name__ == "__main__":
    run_exercise()
