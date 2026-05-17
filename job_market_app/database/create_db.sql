CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL
);

CREATE TABLE companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    inn TEXT,
    kpp TEXT,
    ogrn TEXT
);

CREATE TABLE regions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    region_code TEXT
);

CREATE TABLE specializations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE vacancies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,
    created_at TEXT,

    company_id INTEGER,
    region_id INTEGER,
    specialization_id INTEGER,

    salary_from REAL,
    salary_to REAL,

    FOREIGN KEY (company_id) REFERENCES companies(id),
    FOREIGN KEY (region_id) REFERENCES regions(id),
    FOREIGN KEY (specialization_id) REFERENCES specializations(id)
);

INSERT INTO users (login, password, full_name, role)
VALUES
('admin', 'admin', 'Администратор', 'admin'),
('guest', 'guest', 'Гость', 'guest');