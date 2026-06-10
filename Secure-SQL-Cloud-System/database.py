import sqlite3

DB_NAME = "database/secure.db"
def get_connection():
    conn = sqlite3.connect(
        DB_NAME,
        timeout=10
    )
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        encrypted_password TEXT,
        capability_code TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attack_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        payload TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()