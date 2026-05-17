from models.database import get_connection

conn = get_connection()

rows = conn.execute('SELECT "Артикул", "Фото" FROM products').fetchall()

for r in rows:
    print(r)

conn.close()