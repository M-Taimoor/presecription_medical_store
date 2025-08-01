import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )


# ✅ Open a new database connection
def open_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as e:
        print(f"Error connecting to DB: {e}")
        return None

# ✅ Close the connection and cursor safely
def close_connection(conn, cursor=None):
    if cursor is not None:
        try:
            cursor.close()
        except mysql.connector.Error as e:
            print(f"Error closing cursor: {e}")
    if conn is not None:
        try:
            conn.close()
        except mysql.connector.Error as e:
            print(f"Error closing connection: {e}")
