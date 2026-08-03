import mysql.connector
import os

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "password123"),
        database=os.getenv("DB_NAME", "mini_soc"),
        auth_plugin='mysql_native_password',
        ssl_disabled=True
    )
    """Returns a direct relational connection handle to our MySQL container."""

def init_db():
    """Constructs the SQL database structure required to map auto-blocked addresses."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            attacker_ip VARCHAR(45),
            attack_type VARCHAR(50),
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status VARCHAR(20) DEFAULT 'BLOCKED'
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_alert(ip, attack_type):
    """Inserts an incident log entry row using clean parameterized query tokens."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO alerts (attacker_ip, attack_type) VALUES (%s, %s)",
        (ip, attack_type)
    )
    conn.commit()
    cursor.close()
    conn.close()
