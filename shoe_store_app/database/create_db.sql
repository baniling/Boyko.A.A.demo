CREATE TABLE roles(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
);

INSERT INTO roles(name) VALUES
('Гость'),
('Клиент'),
('Менеджер'),
('Администратор');


CREATE TABLE users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    login TEXT,
    password TEXT,
    role_id INTEGER,
    FOREIGN KEY(role_id) REFERENCES roles(id)
);


CREATE TABLE suppliers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
);


CREATE TABLE manufacturers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
);


CREATE TABLE categories(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
);


CREATE TABLE products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    unit TEXT,
    price REAL,
    supplier_id INTEGER,
    manufacturer_id INTEGER,
    category_id INTEGER,
    discount INTEGER,
    quantity INTEGER,
    description TEXT,
    image_path TEXT,

    FOREIGN KEY(supplier_id) REFERENCES suppliers(id),
    FOREIGN KEY(manufacturer_id) REFERENCES manufacturers(id),
    FOREIGN KEY(category_id) REFERENCES categories(id)
);


CREATE TABLE pickup_points(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    address TEXT
);


CREATE TABLE orders(
    id INTEGER PRIMARY KEY,
    order_date TEXT,
    delivery_date TEXT,
    pickup_point_id INTEGER,
    client_name TEXT,
    code TEXT,
    status TEXT,

    FOREIGN KEY(pickup_point_id) REFERENCES pickup_points(id)
);


CREATE TABLE order_items(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,

    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
);