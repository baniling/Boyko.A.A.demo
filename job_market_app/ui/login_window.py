from PyQt5.QtWidgets import *

from models.database import get_connection

from ui.vacancies_window import VacanciesWindow


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Авторизация")

        self.setGeometry(500, 300, 300, 200)

        # Поле логина

        self.login_input = QLineEdit()

        self.login_input.setPlaceholderText(
            "Логин"
        )

        # Поле пароля

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Пароль"
        )

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        # Кнопки

        login_btn = QPushButton("Войти")

        guest_btn = QPushButton(
            "Войти как гость"
        )

        login_btn.clicked.connect(self.login)

        guest_btn.clicked.connect(
            self.guest_login
        )

        # Layout

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Логин"))

        layout.addWidget(self.login_input)

        layout.addWidget(QLabel("Пароль"))

        layout.addWidget(self.password_input)

        layout.addWidget(login_btn)

        layout.addWidget(guest_btn)

        self.setLayout(layout)

    # ==========================
    # Авторизация
    # ==========================

    def login(self):

        login = self.login_input.text()

        password = self.password_input.text()

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
            id,
            full_name,
            role

        FROM users

        WHERE
            login=?
            AND password=?
        """, (
            login,
            password
        ))

        user = cursor.fetchone()

        conn.close()

        if user:

            user_id = user[0]

            full_name = user[1]

            role = user[2]

            print(
                "USER:",
                full_name,
                "ROLE:",
                role
            )

            self.vacancies_window = VacanciesWindow(
                full_name,
                role
            )

            self.vacancies_window.show()

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Неверный логин или пароль"
            )

    # ==========================
    # Гость
    # ==========================

    def guest_login(self):

        self.vacancies_window = VacanciesWindow(
            "Гость",
            "guest"
        )

        self.vacancies_window.show()

        self.close()