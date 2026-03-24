import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"],
        autocommit=True
    )

def insert_or_update_file(path, file_hash):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO files (path, hash)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE hash=%s
    """, (path, file_hash, file_hash))

    cursor.close()
    conn.close()

def get_file_hash(path):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT hash FROM files WHERE path=%s", (path,))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result[0] if result else None