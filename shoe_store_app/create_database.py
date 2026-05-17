import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(base_dir, "database", "database.db")
sql_path = os.path.join(base_dir, "database", "create_db.sql")

conn = sqlite3.connect(db_path)

with open(sql_path, "r", encoding="utf-8") as f:
    sql = f.read()

conn.executescript(sql)

conn.commit()
conn.close()

print("База данных успешно создана!")