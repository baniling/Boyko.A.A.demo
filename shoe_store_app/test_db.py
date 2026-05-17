import pandas as pd
import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(base_dir, "database", "database.db")
excel_path = os.path.join(base_dir, "import_data", "user_import.xlsx")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

users = pd.read_excel(excel_path)

# словарь ролей
roles_map = {
    "Администратор": 4,
    "Менеджер": 3,
    "Клиент": 2
}

for _, row in users.iterrows():

    role_name = str(row["Роль сотрудника"]).strip()

    role_id = roles_map.get(role_name)

    if role_id is None:
        print("Неизвестная роль:", role_name)
        continue

    cursor.execute("""
        INSERT INTO users(full_name, login, password, role_id)
        VALUES (?, ?, ?, ?)
    """, (
        row["ФИО"],
        row["Логин"],
        row["Пароль"],
        role_id
    ))

conn.commit()
conn.close()

print("Пользователи успешно импортированы!")