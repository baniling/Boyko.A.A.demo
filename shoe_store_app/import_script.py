import pandas as pd
import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(base_dir, "database", "database.db")
excel_path = os.path.join(base_dir, "import_data", "Tovar.xlsx")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

products = pd.read_excel(excel_path)

for _, row in products.iterrows():

    # категория
    category = row["Категория товара"]

    cursor.execute("SELECT id FROM categories WHERE name=?", (category,))
    result = cursor.fetchone()

    if result:
        category_id = result[0]
    else:
        cursor.execute("INSERT INTO categories(name) VALUES(?)", (category,))
        category_id = cursor.lastrowid

    # производитель
    manufacturer = row["Производитель"]

    cursor.execute("SELECT id FROM manufacturers WHERE name=?", (manufacturer,))
    result = cursor.fetchone()

    if result:
        manufacturer_id = result[0]
    else:
        cursor.execute("INSERT INTO manufacturers(name) VALUES(?)", (manufacturer,))
        manufacturer_id = cursor.lastrowid

    # поставщик
    supplier = row["Поставщик"]

    cursor.execute("SELECT id FROM suppliers WHERE name=?", (supplier,))
    result = cursor.fetchone()

    if result:
        supplier_id = result[0]
    else:
        cursor.execute("INSERT INTO suppliers(name) VALUES(?)", (supplier,))
        supplier_id = cursor.lastrowid

    # путь к изображению
    image_name = row["Фото"]
    image_path = os.path.join("images", str(image_name))

    cursor.execute("""
    INSERT INTO products(
        id,
        name,
        unit,
        price,
        supplier_id,
        manufacturer_id,
        category_id,
        discount,
        quantity,
        description,
        image_path
    )
    VALUES(?,?,?,?,?,?,?,?,?,?,?)
    """,(
        row["Артикул"],
        row["Наименование товара"],
        row["Единица измерения"],
        row["Цена"],
        supplier_id,
        manufacturer_id,
        category_id,
        row["Действующая скидка"],
        row["Кол-во на складе"],
        row["Описание товара"],
        image_path
    ))

conn.commit()
conn.close()

print("Товары успешно импортированы!")