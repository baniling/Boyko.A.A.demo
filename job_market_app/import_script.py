import pandas as pd
import sqlite3
import os


BASE_DIR = os.path.dirname(__file__)

DB_PATH = os.path.join(
    BASE_DIR,
    "database",
    "database.db"
)

IMPORT_DIR = os.path.join(
    BASE_DIR,
    "import"
)


conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()


# =========================
# REGIONS
# =========================

regions_file = os.path.join(
    IMPORT_DIR,
    "Регион_import.xlsx"
)

regions_df = pd.read_excel(regions_file)

for _, row in regions_df.iterrows():

    cursor.execute(
        """
        INSERT INTO regions (
            name,
            region_code
        )
        VALUES (?, ?)
        """,
        (
            row["Регион"],
            str(row["Код"])
        )
    )


# =========================
# SPECIALIZATIONS
# =========================

specializations_file = os.path.join(
    IMPORT_DIR,
    "Специализация_import.xlsx"
)

specializations_df = pd.read_excel(
    specializations_file
)

for _, row in specializations_df.iterrows():

    cursor.execute(
        """
        INSERT INTO specializations (
            name
        )
        VALUES (?)
        """,
        (
            row["Специализация"],
        )
    )


# =========================
# COMPANIES
# =========================

companies_file = os.path.join(
    IMPORT_DIR,
    "Компании_import.xlsx"
)

companies_df = pd.read_excel(companies_file)

for _, row in companies_df.iterrows():

    cursor.execute(
        """
        INSERT INTO companies (
            name,
            email,
            inn,
            kpp,
            ogrn
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            row["Компания"],
            str(row["ЭлектроннаяПочта"]),
            str(row["ИНН"]),
            str(row["КПП"]),
            str(row["ОГРН"])
        )
    )


# =========================
# VACANCIES
# =========================

vacancies_file = os.path.join(
    IMPORT_DIR,
    "Вакансии_import.xlsx"
)

vacancies_df = pd.read_excel(vacancies_file)

for _, row in vacancies_df.iterrows():

    # company id

    cursor.execute(
        """
        SELECT id
        FROM companies
        WHERE name=?
        """,
        (
            row["Компания"],
        )
    )

    company = cursor.fetchone()

    company_id = company[0] if company else None

    # region id

    cursor.execute(
        """
        SELECT id
        FROM regions
        WHERE name=?
        """,
        (
            row["Регион"],
        )
    )

    region = cursor.fetchone()

    region_id = region[0] if region else None

    # specialization id

    cursor.execute(
        """
        SELECT id
        FROM specializations
        WHERE name=?
        """,
        (
            row["Специализация"],
        )
    )

    specialization = cursor.fetchone()

    specialization_id = (
        specialization[0]
        if specialization
        else None
    )

    cursor.execute(
        """
        INSERT INTO vacancies (
            title,
            created_at,
            company_id,
            region_id,
            specialization_id,
            salary_from,
            salary_to
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            row["Вакансия"],
            str(row["ДатаСоздания"]),
            company_id,
            region_id,
            specialization_id,
            row["ЗарплатаОт"],
            row["ЗарплатаДо"]
        )
    )


conn.commit()

conn.close()

print("Импорт завершён")