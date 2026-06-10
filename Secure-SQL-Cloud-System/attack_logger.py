from database import get_connection

def log_attack(payload):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO attack_logs(payload)
        VALUES(?)
        """,
        (payload,)
    )

    conn.commit()

    conn.close()