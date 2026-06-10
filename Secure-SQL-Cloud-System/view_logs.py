import sqlite3

conn = sqlite3.connect("database/secure.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM attack_logs")

logs = cursor.fetchall()

for log in logs:
    print(log)

conn.close()