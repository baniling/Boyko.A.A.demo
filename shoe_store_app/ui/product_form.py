import random
import string
from PyQt5.QtWidgets import *
from models.database import get_connection


class ProductForm(QWidget):

    def __init__(self, parent=None, product_id=None):
        super().__init__()

        self.parent = parent
        self.product_id = product_id

        self.setWindowTitle("Товар")
        self.setGeometry(400, 300, 400, 500)

        layout = QVBoxLayout()

        # название
        layout.addWidget(QLabel("Название"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)

        # цена
        layout.addWidget(QLabel("Цена"))
        self.price_input = QLineEdit()
        layout.addWidget(self.price_input)

        # скидка
        layout.addWidget(QLabel("Скидка"))
        self.discount_input = QLineEdit()
        layout.addWidget(self.discount_input)

        # количество
        layout.addWidget(QLabel("Количество"))
        self.quantity_input = QLineEdit()
        layout.addWidget(self.quantity_input)

        # изображение
        layout.addWidget(QLabel("Имя изображения (например 1.jpg)"))
        self.image_input = QLineEdit()
        layout.addWidget(self.image_input)

        # категория
        layout.addWidget(QLabel("Категория"))
        self.category_combo = QComboBox()
        layout.addWidget(self.category_combo)

        # кнопка сохранить
        save_btn = QPushButton("Сохранить")
        save_btn.clicked.connect(self.save_product)

        layout.addWidget(save_btn)

        self.setLayout(layout)

        self.load_categories()

        if self.product_id:
            self.load_product()

    # загрузка категорий
    def load_categories(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id, name FROM categories")

        categories = cursor.fetchall()

        self.category_combo.clear()

        for cat in categories:
            self.category_combo.addItem(cat[1], cat[0])

        conn.close()

    # загрузка товара для редактирования
    def load_product(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT name, price, discount, quantity, image_path, category_id
        FROM products
        WHERE id=?
        """, (self.product_id,))

        product = cursor.fetchone()

        conn.close()

        if product:
            self.name_input.setText(product[0])
            self.price_input.setText(str(product[1]))
            self.discount_input.setText(str(product[2]))
            self.quantity_input.setText(str(product[3]))
            self.image_input.setText(product[4])

            index = self.category_combo.findData(product[5])
            self.category_combo.setCurrentIndex(index)

    # сохранение товара
    def save_product(self):

        try:

            name = self.name_input.text()

            if not name:
                QMessageBox.warning(self, "Ошибка", "Введите название товара")
                return

            price = float(self.price_input.text())
            discount = float(self.discount_input.text())
            quantity = int(self.quantity_input.text())

            image = self.image_input.text()
            category_id = self.category_combo.currentData()

        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Проверьте правильность чисел")
            return

        conn = get_connection()
        cursor = conn.cursor()

        if self.product_id:

            cursor.execute("""
            UPDATE products
            SET name=?, price=?, discount=?, quantity=?, image_path=?, category_id=?
            WHERE id=?
            """, (name, price, discount, quantity, image, category_id, self.product_id))

        else:

            cursor.execute("""
            INSERT INTO products(name, price, discount, quantity, image_path, category_id)
            VALUES(?,?,?,?,?,?)
            """, (name, price, discount, quantity, image, category_id))

        conn.commit()
        conn.close()

        QMessageBox.information(self, "Успех", "Товар сохранён")

        if self.parent:
            self.parent.load_products()

        self.close()