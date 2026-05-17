from models.database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("DELETE FROM products WHERE id IS NULL")

conn.commit()
conn.close()

print("Мусорные товары удалены")