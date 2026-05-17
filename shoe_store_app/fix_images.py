from models.database import get_connection

conn = get_connection()
cursor = conn.cursor()

rows = cursor.execute("SELECT rowid FROM products").fetchall()

for i, row in enumerate(rows, start=1):

    image_name = f"{i}.jpg"

    cursor.execute("""
    UPDATE products
    SET image_path = ?
    WHERE rowid = ?
    """, (image_name, row[0]))

conn.commit()
conn.close()

print("Картинки обновлены")