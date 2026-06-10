from database import get_connection
from encryption import encrypt_data, decrypt_data
from capability_manager import generate_capability

def register_user(username, password):

    encrypted_password = encrypt_data(password)

    capability = generate_capability()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users(
            username,
            encrypted_password,
            capability_code
        )
        VALUES(?,?,?)
        """,
        (
            username,
            encrypted_password,
            capability
        )
    )

    conn.commit()
    conn.close()

    return capability


def verify_user(username, password, capability):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT encrypted_password,
               capability_code
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if not user:
        return False

    stored_password = decrypt_data(
        user["encrypted_password"]
    )

    if (
        stored_password == password
        and
        user["capability_code"] == capability
    ):
        return True

    return False