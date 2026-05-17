from PyQt5.QtWidgets import *
from models.database import get_connection
from ui.products_window import ProductsWindow

class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Авторизация")
        self.setGeometry(500, 300, 300, 200)

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Логин")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.Password)

        login_btn = QPushButton("Войти")
        guest_btn = QPushButton("Войти как гость")

        login_btn.clicked.connect(self.login)
        guest_btn.clicked.connect(self.guest_login)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Логин"))
        layout.addWidget(self.login_input)

        layout.addWidget(QLabel("Пароль"))
        layout.addWidget(self.password_input)

        layout.addWidget(login_btn)
        layout.addWidget(guest_btn)

        self.setLayout(layout)


    def login(self):

        login = self.login_input.text()
        password = self.password_input.text()

        conn = get_connection()

        user = conn.execute("""
        SELECT id, full_name, role_id
        FROM users
        WHERE login=? AND password=?
        """,(login,password)).fetchone()

        conn.close()

        if user:

            print("USER:", user[1], "ROLE ID:", user[2])

            self.products_window = ProductsWindow(user[1], user[2])
            self.products_window.show()
            self.close()
        else:
            QMessageBox.warning(self,"Ошибка","Неверный логин или пароль")

    def guest_login(self):
        self.products_window = ProductsWindow("Гость", 0)
        self.products_window.show()
        self.close()