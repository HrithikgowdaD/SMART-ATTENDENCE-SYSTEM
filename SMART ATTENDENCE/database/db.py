import sys
import os
import mysql.connector

# Setup for importing config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def connect_db():
    """Establish connection to MySQL server"""
    try:
        return mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
    except Exception as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_table():
    """Initialize the database table if needed"""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                date VARCHAR(20),
                time VARCHAR(30)
            )
        """)
        conn.commit()
        cursor.close()
        conn.close()

def insert_attendance(name, date, time):
    """Save a new recognition entry into the database"""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "INSERT INTO attendance (name, date, time) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, date, time))
        conn.commit()
        cursor.close()
        conn.close()

def fetch_all():
    """Get every record in the table"""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM attendance")
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return results
    return []

def fetch_by_date(day):
    """Filter records by a specific date"""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM attendance WHERE date = %s", (day,))
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return results
    return []

# Initialize database on startup
if __name__ == "__main__":
    create_table()
else:
    # Auto-create table when imported by dashboard
    try:
        create_table()
    except:
        pass