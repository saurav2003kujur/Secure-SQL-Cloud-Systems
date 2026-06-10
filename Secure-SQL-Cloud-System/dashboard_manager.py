from database import get_connection

def get_dashboard_stats():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM users"
    )
    total_users = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attack_logs"
    )
    total_attacks = cursor.fetchone()[0]

    conn.close()

    return {
        "total_users": total_users,
        "total_attacks": total_attacks
    }