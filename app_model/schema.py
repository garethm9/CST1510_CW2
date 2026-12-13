
def create_user_table(conn):
    """Create the users table if it does not exist."""

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            profile_picture TEXT
        )
    """)

    # Add profile_picture to existing databases if missing
    cur.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cur.fetchall()]

    if "profile_picture" not in columns:
        cur.execute("""
            ALTER TABLE users
            ADD COLUMN profile_picture TEXT
        """)

    conn.commit()
    cur.close()
