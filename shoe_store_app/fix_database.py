from models.database import get_connection

conn = get_connection()
cursor = conn.cursor()

# удаляем старую таблицу
cursor.execute("DROP TABLE IF EXISTS products")

# создаём новую таблицу
cursor.execute("""
CREATE TABLE products(
    id TEXT PRIMARY KEY,
    name TEXT,
    price REAL,
    discount INTEGER,
    quantity INTEGER,
    image_path TEXT,
    category_id INTEGER
)
""")

conn.commit()
conn.close()

print("Таблица products пересоздана")