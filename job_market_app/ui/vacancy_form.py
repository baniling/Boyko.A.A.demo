from PyQt5.QtWidgets import *

from models.database import get_connection


class VacancyForm(QWidget):

    def __init__(self, parent=None, vacancy_id=None):
        super().__init__()

        self.parent = parent

        self.vacancy_id = vacancy_id

        self.setWindowTitle("Вакансия")

        self.setGeometry(400, 300, 500, 500)

        layout = QVBoxLayout()

        # Название вакансии

        layout.addWidget(QLabel("Название вакансии"))

        self.title_input = QLineEdit()

        layout.addWidget(self.title_input)

        # Компания

        layout.addWidget(QLabel("Компания"))

        self.company_combo = QComboBox()

        layout.addWidget(self.company_combo)

        # Регион

        layout.addWidget(QLabel("Регион"))

        self.region_combo = QComboBox()

        layout.addWidget(self.region_combo)

        # Специализация

        layout.addWidget(QLabel("Специализация"))

        self.specialization_combo = QComboBox()

        layout.addWidget(self.specialization_combo)

        # Зарплата от

        layout.addWidget(QLabel("Зарплата от"))

        self.salary_from_input = QLineEdit()

        layout.addWidget(self.salary_from_input)

        # Зарплата до

        layout.addWidget(QLabel("Зарплата до"))

        self.salary_to_input = QLineEdit()

        layout.addWidget(self.salary_to_input)

        # Кнопка сохранить

        save_btn = QPushButton("Сохранить")

        save_btn.clicked.connect(self.save_vacancy)

        layout.addWidget(save_btn)

        self.setLayout(layout)

        self.load_companies()

        self.load_regions()

        self.load_specializations()

        if self.vacancy_id:
            self.load_vacancy()

    # ==========================
    # Загрузка combobox
    # ==========================

    def load_companies(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT id, name
        FROM companies
        """)

        companies = cursor.fetchall()

        self.company_combo.clear()

        for company in companies:

            self.company_combo.addItem(
                company[1],
                company[0]
            )

        conn.close()

    def load_regions(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT id, name
        FROM regions
        """)

        regions = cursor.fetchall()

        self.region_combo.clear()

        for region in regions:

            self.region_combo.addItem(
                region[1],
                region[0]
            )

        conn.close()

    def load_specializations(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT id, name
        FROM specializations
        """)

        specializations = cursor.fetchall()

        self.specialization_combo.clear()

        for specialization in specializations:

            self.specialization_combo.addItem(
                specialization[1],
                specialization[0]
            )

        conn.close()

    # ==========================
    # Загрузка вакансии
    # ==========================

    def load_vacancy(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
            title,
            company_id,
            region_id,
            specialization_id,
            salary_from,
            salary_to

        FROM vacancies

        WHERE id=?
        """, (self.vacancy_id,))

        vacancy = cursor.fetchone()

        conn.close()

        if vacancy:

            self.title_input.setText(vacancy[0])

            company_index = self.company_combo.findData(
                vacancy[1]
            )

            self.company_combo.setCurrentIndex(
                company_index
            )

            region_index = self.region_combo.findData(
                vacancy[2]
            )

            self.region_combo.setCurrentIndex(
                region_index
            )

            specialization_index = (
                self.specialization_combo.findData(
                    vacancy[3]
                )
            )

            self.specialization_combo.setCurrentIndex(
                specialization_index
            )

            self.salary_from_input.setText(
                str(vacancy[4])
            )

            self.salary_to_input.setText(
                str(vacancy[5])
            )

    # ==========================
    # Сохранение
    # ==========================

    def save_vacancy(self):

        try:

            title = self.title_input.text()

            if not title:

                QMessageBox.warning(
                    self,
                    "Ошибка",
                    "Введите название вакансии"
                )

                return

            salary_from = float(
                self.salary_from_input.text()
            )

            salary_to = float(
                self.salary_to_input.text()
            )

            if salary_from < 0 or salary_to < 0:

                QMessageBox.warning(
                    self,
                    "Ошибка",
                    "Зарплата не может быть отрицательной"
                )

                return

            company_id = (
                self.company_combo.currentData()
            )

            region_id = (
                self.region_combo.currentData()
            )

            specialization_id = (
                self.specialization_combo.currentData()
            )

        except ValueError:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите корректные числа"
            )

            return

        conn = get_connection()

        cursor = conn.cursor()

        # Редактирование

        if self.vacancy_id:

            cursor.execute("""
            UPDATE vacancies

            SET
                title=?,
                company_id=?,
                region_id=?,
                specialization_id=?,
                salary_from=?,
                salary_to=?

            WHERE id=?
            """, (
                title,
                company_id,
                region_id,
                specialization_id,
                salary_from,
                salary_to,
                self.vacancy_id
            ))

        # Добавление

        else:

            cursor.execute("""
            INSERT INTO vacancies(
                title,
                company_id,
                region_id,
                specialization_id,
                salary_from,
                salary_to
            )
            VALUES(?,?,?,?,?,?)
            """, (
                title,
                company_id,
                region_id,
                specialization_id,
                salary_from,
                salary_to
            ))

        conn.commit()

        conn.close()

        QMessageBox.information(
            self,
            "Успех",
            "Вакансия сохранена"
        )

        if self.parent:
            self.parent.load_vacancies()

        self.close()