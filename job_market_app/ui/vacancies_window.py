from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QHeaderView
from ui.vacancy_form import VacancyForm
from models.database import get_connection


class VacanciesWindow(QWidget):

    def __init__(self, user_name, role_id):
        super().__init__()

        self.user_name = user_name
        self.role_id = role_id

        self.setWindowTitle("Список вакансий")
        self.setGeometry(300, 200, 1000, 600)

        self.layout = QVBoxLayout()

        # Информация о пользователе
        self.user_label = QLabel(f"Пользователь: {self.user_name}")
        self.layout.addWidget(self.user_label)

        # Поиск
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск вакансий")

        self.search_input.textChanged.connect(self.load_vacancies)

        self.layout.addWidget(self.search_input)

        # Сортировка
        self.sort_combo = QComboBox()

        self.sort_combo.addItems([
            "Без сортировки",
            "Зарплата ↑",
            "Зарплата ↓"
        ])

        self.sort_combo.currentIndexChanged.connect(
            self.load_vacancies
        )

        self.layout.addWidget(self.sort_combo)

        # Кнопка выхода
        self.logout_btn = QPushButton("Выйти")

        self.logout_btn.clicked.connect(self.logout)

        self.layout.addWidget(self.logout_btn)

        # Кнопки управления
        buttons_layout = QHBoxLayout()

        self.add_btn = QPushButton("Добавить вакансию")
        self.edit_btn = QPushButton("Редактировать")
        self.delete_btn = QPushButton("Удалить")

        # Права доступа

        # Гость
        if self.role_id == "guest":

            self.add_btn.setEnabled(False)

            self.edit_btn.setEnabled(False)

            self.delete_btn.setEnabled(False)

        # Администратор
        elif self.role_id == "admin":

            pass

        buttons_layout.addWidget(self.add_btn)
        buttons_layout.addWidget(self.edit_btn)
        buttons_layout.addWidget(self.delete_btn)

        self.layout.addLayout(buttons_layout)
        self.add_btn.clicked.connect(self.add_vacancy)
        self.edit_btn.clicked.connect(self.edit_vacancy)
        self.delete_btn.clicked.connect(self.delete_vacancy)

        # Таблица
        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Вакансия",
            "Компания",
            "Регион",
            "Специализация",
            "Зарплата от",
            "Зарплата до"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.setColumnHidden(0, True)

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.layout.addWidget(self.table)

        self.table.cellDoubleClicked.connect(
            self.open_edit_form
        )

        self.setLayout(self.layout)

        self.load_vacancies()

    def load_vacancies(self):

        conn = get_connection()

        cursor = conn.cursor()

        search_text = self.search_input.text()

        sort_option = self.sort_combo.currentText()

        order_sql = ""

        if sort_option == "Зарплата ↑":
            order_sql = "ORDER BY vacancies.salary_from ASC"

        elif sort_option == "Зарплата ↓":
            order_sql = "ORDER BY vacancies.salary_from DESC"

        query = f"""
        SELECT
            vacancies.id,
            vacancies.title,
            companies.name,
            regions.name,
            specializations.name,
            vacancies.salary_from,
            vacancies.salary_to

        FROM vacancies

        LEFT JOIN companies
            ON vacancies.company_id = companies.id

        LEFT JOIN regions
            ON vacancies.region_id = regions.id

        LEFT JOIN specializations
            ON vacancies.specialization_id = specializations.id

        WHERE
            vacancies.title LIKE ?
            OR companies.name LIKE ?
            OR regions.name LIKE ?
            OR specializations.name LIKE ?

        {order_sql}
        """

        cursor.execute(
            query,
            (
                f"%{search_text}%",
                f"%{search_text}%",
                f"%{search_text}%",
                f"%{search_text}%"
            )
        )

        vacancies = cursor.fetchall()

        self.table.setRowCount(len(vacancies))

        for row_index, vacancy in enumerate(vacancies):

            vacancy_id = vacancy[0]
            title = vacancy[1]
            company = vacancy[2]
            region = vacancy[3]
            specialization = vacancy[4]
            salary_from = vacancy[5]
            salary_to = vacancy[6]

            self.table.setItem(
                row_index,
                0,
                QTableWidgetItem(str(vacancy_id))
            )

            self.table.setItem(
                row_index,
                1,
                QTableWidgetItem(str(title))
            )

            self.table.setItem(
                row_index,
                2,
                QTableWidgetItem(str(company))
            )

            self.table.setItem(
                row_index,
                3,
                QTableWidgetItem(str(region))
            )

            self.table.setItem(
                row_index,
                4,
                QTableWidgetItem(str(specialization))
            )

            self.table.setItem(
                row_index,
                5,
                QTableWidgetItem(str(salary_from))
            )

            self.table.setItem(
                row_index,
                6,
                QTableWidgetItem(str(salary_to))
            )

            # Подсветка зарплаты > 100000

            if salary_from and salary_from > 100000:

                color = QColor("#2E8B57")

                for col in range(self.table.columnCount()):

                    item = self.table.item(row_index, col)

                    if item:
                        item.setBackground(color)

        conn.close()

    def logout(self):

        from ui.login_window import LoginWindow

        self.login_window = LoginWindow()

        self.login_window.show()

        self.close()
        
    def add_vacancy(self):

        self.form = VacancyForm(self)

        self.form.show()

    def edit_vacancy(self):

        selected = self.table.currentRow()

        if selected < 0:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Выберите вакансию"
            )
            return

        vacancy_id = self.table.item(selected, 0).text()

        self.form = VacancyForm(
            self,
            vacancy_id
        )

        self.form.show()

    def delete_vacancy(self):

        selected = self.table.currentRow()

        if selected < 0:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Выберите вакансию"
            )
            return

        vacancy_id = self.table.item(selected, 0).text()

        reply = QMessageBox.question(
            self,
            "Удаление",
            "Удалить вакансию?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM vacancies
            WHERE id=?
            """,
            (vacancy_id,)
        )

        conn.commit()

        conn.close()

        self.load_vacancies()

    def open_edit_form(self, row, column):

        vacancy_id = self.table.item(row, 0).text()

        self.form = VacancyForm(
            self,
            vacancy_id
        )

        self.form.show()