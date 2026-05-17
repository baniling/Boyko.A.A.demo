from PyQt5.QtCore import Qt
from ui.product_form import ProductForm
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPixmap, QColor
from models.database import get_connection
from PyQt5.QtWidgets import QHeaderView
import os

class ProductsWindow(QWidget):

    def __init__(self, user_name, role_id):
        super().__init__()
        self.user_name = user_name
        self.role_id = role_id
        self.setWindowTitle("Список товаров")
        self.setGeometry(300, 200, 900, 600)

        self.layout = QVBoxLayout()

        logo = QLabel()

        base_dir = os.path.dirname(os.path.dirname(__file__))
        logo_path = os.path.join(base_dir, "images", "logo.png")

        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            logo.setPixmap(pixmap)
            logo.setScaledContents(True)
            logo.setFixedSize(200, 80)

        self.layout.addWidget(logo)

        # информация о пользователе
        self.user_label = QLabel(f"Пользователь: {self.user_name}")
        self.layout.addWidget(self.user_label)

        # поле поиска
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск товара")

        self.search_input.textChanged.connect(self.load_products)

        self.layout.addWidget(self.search_input)

        # сортировка
        self.sort_combo = QComboBox()
        self.sort_combo.addItems([
            "Без сортировки",
            "Количество ↑",
            "Количество ↓"
        ])

        self.sort_combo.currentIndexChanged.connect(self.load_products)

        self.layout.addWidget(self.sort_combo)

        self.logout_btn = QPushButton("Выйти")
        self.logout_btn.clicked.connect(self.logout)

        self.layout.addWidget(self.logout_btn)

        # кнопки управления товарами
        buttons_layout = QHBoxLayout()

        self.add_btn = QPushButton("Добавить товар")
        self.edit_btn = QPushButton("Редактировать")
        self.delete_btn = QPushButton("Удалить")
       
        # управление доступом по ролям

        # гость
        if self.role_id == 0:
            self.add_btn.setEnabled(False)
            self.edit_btn.setEnabled(False)
            self.delete_btn.setEnabled(False)

        # клиент
        elif self.role_id == 2:
            self.add_btn.setEnabled(False)
            self.edit_btn.setEnabled(False)
            self.delete_btn.setEnabled(False)

        # менеджер
        elif self.role_id == 3:
            self.delete_btn.setEnabled(False)

        # администратор
        elif self.role_id >= 4:
            pass

        buttons_layout.addWidget(self.add_btn)
        buttons_layout.addWidget(self.edit_btn)
        buttons_layout.addWidget(self.delete_btn)

        self.layout.addLayout(buttons_layout)

        self.add_btn.clicked.connect(self.add_product)
        self.edit_btn.clicked.connect(self.edit_product)
        self.delete_btn.clicked.connect(self.delete_product)

        # таблица
        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.verticalHeader().setDefaultSectionSize(70)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setColumnWidth(1, 100)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Фото",
            "Название",
            "Цена",
            "Скидка",
            "Количество",
            "Категория"
        ])
        
        self.table.resizeColumnsToContents()
        
        self.table.resizeColumnsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)

        self.table.cellDoubleClicked.connect(self.open_edit_form)
        
        self.layout.addWidget(self.table)
        self.table.setColumnHidden(0, True)
        self.setLayout(self.layout)

        self.load_products()

        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

    def load_products(self):

        conn = get_connection()

        cursor = conn.cursor()

        search_text = self.search_input.text()

        sort_option = self.sort_combo.currentText()

        order_sql = ""

        if sort_option == "Количество ↑":
            order_sql = "ORDER BY products.quantity ASC"

        elif sort_option == "Количество ↓":
            order_sql = "ORDER BY products.quantity DESC"

        query = f"""
        SELECT 
        products.id,
        products.name,
        products.price,
        products.discount,
        products.quantity,
        products.image_path,
        categories.name
        FROM products
        LEFT JOIN categories
        ON products.category_id = categories.id
        WHERE products.name LIKE ?
        {order_sql}
        """

        cursor.execute(query,(f"%{search_text}%",))

        products = cursor.fetchall()
        print(products)

        self.table.clearContents()

        self.table.setRowCount(len(products))

        for row_index, product in enumerate(products):

            self.table.setRowHeight(row_index, 70)

            product_id = product[0]
            name = product[1]
            price = product[2]
            discount = product[3]
            quantity = product[4]
            image_path = str(product[5]) if product[5] else ""
            category = product[6]

            # изображение
            label = QLabel()

            base_dir = os.path.dirname(os.path.dirname(__file__))
            images_folder = os.path.join(base_dir, "images")

            full_image_path = os.path.join(images_folder, image_path) if image_path else os.path.join(images_folder, "picture.png")
            print(full_image_path)
            
            if os.path.exists(full_image_path):
                pixmap = QPixmap(full_image_path)
            else:
                pixmap = QPixmap(os.path.join(images_folder, "picture.png"))

            label.setPixmap(pixmap.scaled(80, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation))

            self.table.setItem(row_index, 0, QTableWidgetItem(str(product_id)))

            self.table.setCellWidget(row_index, 1, label)

            # название
            item = QTableWidgetItem(name)
            item.setData(Qt.UserRole, product_id)

            self.table.setItem(row_index, 2, item)

            # цена
            price_text = str(price)

            if discount > 0:
                new_price = price - price * discount / 100
                price_text = f"{price} -> {round(new_price,3)}"

            self.table.setItem(row_index, 3, QTableWidgetItem(price_text))

            # скидка
            self.table.setItem(row_index, 4, QTableWidgetItem(str(discount)))

            # количество
            self.table.setItem(row_index, 5, QTableWidgetItem(str(quantity)))

            # категория
            self.table.setItem(row_index, 6, QTableWidgetItem(category))

            # подсветка строки

            if quantity == 0:
                color = QColor("#87CEFA")  # голубой
            elif discount > 15:
                color = QColor("#2E8B57")  # зеленый
            else:
                color = None

            if color:
                for col in range(self.table.columnCount()):
                    if col == 1:   # пропускаем колонку с картинкой
                        continue

                    item = self.table.item(row_index, col)

                    if item:
                        item.setBackground(color)

        conn.close()

    def logout(self):

        from ui.login_window import LoginWindow

        self.login_window = LoginWindow()
        self.login_window.show()

        self.close()
    
    def add_product(self):

        self.form = ProductForm(self)
        self.form.show()

    def edit_product(self):

        selected = self.table.currentRow()

        if selected < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите товар")
            return

        product_id = self.table.item(selected,0).text()
        print("EDIT PRODUCT ID =", product_id)

        self.form = ProductForm(self, product_id)
        self.form.show()

    def delete_product(self):

        selected = self.table.currentRow()

        if selected < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите товар")
            return

        product_id = self.table.item(selected,0).text()

        print("DELETE PRODUCT ID =", product_id)

        reply = QMessageBox.question(
            self,
            "Удаление",
            "Удалить товар?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM products WHERE id=?", (product_id,))

        conn.commit()
        conn.close()

        self.table.resizeColumnsToContents()

        self.load_products()

    def open_edit_form(self, row, column):

        product_id = self.table.item(row,0).text()

        self.form = ProductForm(self, product_id)
        self.form.show()