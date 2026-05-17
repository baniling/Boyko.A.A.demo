from models.database import get_connection

conn = get_connection()
cursor = conn.cursor()

categories = [
    ("Мужская обувь",),
    ("Женская обувь",)
]

cursor.executemany(
    "INSERT INTO categories(name) VALUES(?)",
    categories
)

conn.commit()
conn.close()

print("Категории добавлены")