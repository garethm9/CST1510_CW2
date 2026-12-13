
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open the database and return a configured connection."""

    path = Path(path)

    # Ensure the DATA directory exists
    path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(
        path,
        timeout=30,
        check_same_thread=False
    )

    # Wait up to 30 seconds if the database is locked
    conn.execute("PRAGMA busy_timeout = 30000")

    # Enable WAL mode for better concurrent access
    conn.execute("PRAGMA journal_mode = WAL")

    return conn
