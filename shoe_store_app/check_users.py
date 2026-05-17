import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "database", "database.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT full_name, login, password FROM users")

for row in cursor.fetchall():
    print(row)

conn.close()