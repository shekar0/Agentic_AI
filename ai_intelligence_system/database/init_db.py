# when this module is executed as part of the `database` package the
# absolute import below will work.  If the script is executed directly from
# inside the database directory (e.g. `python init_db.py`) we fall back to a
# local import so that the module can still be run for quick testing.
try:
    from database.db import get_connection
except ImportError:
    # running as a script from within the `database` folder
    from db import get_connection

def init_db():
    # ensure we know which database file is being used
    from database.db import DB_PATH
    print(f"[init_db] using database at {DB_PATH}")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_query TEXT,
        agent_response TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS saved_sources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT UNIQUE,
        content TEXT,
        saved_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        query TEXT,
        report_content TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()