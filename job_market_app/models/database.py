import sqlite3
import os


BASE_DIR = os.path.dirname(os.path.dirname(__file__))

DB_PATH = os.path.join(BASE_DIR, "database", "database.db")

SQL_PATH = os.path.join(BASE_DIR, "database", "create_db.sql")


def get_connection():

    conn = sqlite3.connect(DB_PATH)

    return conn


def initialize_database():

    # если база уже существует — ничего не делаем
    if os.path.exists(DB_PATH):
        return

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    with open(SQL_PATH, "r", encoding="utf-8") as file:
        sql_script = file.read()

    cursor.executescript(sql_script)

    conn.commit()

    conn.close()

    print("База данных создана")