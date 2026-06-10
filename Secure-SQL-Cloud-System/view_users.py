import sqlite3

conn = sqlite3.connect("database/secure.db")
cursor = conn.cursor()

cursor.execute("""
SELECT id, username, encrypted_password, capability_code
FROM users
""")

users = cursor.fetchall()

for user in users:
    print(user)

conn.close()