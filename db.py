import sqlite3
from contextlib import closing

DB_FILE = "story.db"


def connect():
    connection = sqlite3.connect(DB_FILE)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS turn "
        "(id INTEGER PRIMARY KEY, action TEXT NOT NULL, narration TEXT NOT NULL)"
    )
    return connection


def load_turns():
    with closing(connect()) as connection:
        rows = connection.execute("SELECT action, narration FROM turn ORDER BY id")
        return [{"action": action, "narration": narration} for action, narration in rows]


def save_turn(action, narration):
    with closing(connect()) as connection, connection:
        connection.execute(
            "INSERT INTO turn (action, narration) VALUES (?, ?)", (action, narration)
        )
