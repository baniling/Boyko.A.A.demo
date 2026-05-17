from models.database import get_connection

conn = get_connection()

rows = conn.execute("SELECT image_path FROM products").fetchall()

for r in rows:
    print(r)

conn.close()