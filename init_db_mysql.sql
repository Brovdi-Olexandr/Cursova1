DROP DATABASE IF EXISTS sqli_demo;
CREATE DATABASE sqli_demo CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sqli_demo;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user'
);

CREATE TABLE profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(30),
    address VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    product VARCHAR(100) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'created',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE secrets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    secret_note VARCHAR(255) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

INSERT INTO users (username, password, role) VALUES
('admin', 'admin123', 'admin'),
('katya', 'mypassword', 'user'),
('test', '12345', 'user'),
('vasya', 'qwerty', 'user'),
('misha', 'letmein', 'user'),
('ira', 'password1', 'user'),
('oleg', 'pass123', 'user'),
('anna', 'secret', 'manager');

INSERT INTO profiles (user_id, full_name, email, phone, address) VALUES
(1, 'Admin User', 'admin@example.com', '+380111111111', 'Kyiv, Admin street 1'),
(2, 'Kateryna Petrenko', 'katya@example.com', '+380501112233', 'Lviv, Green street 10'),
(3, 'Test User', 'test@example.com', NULL, 'Odesa, Sea street 5'),
(4, 'Vasyl Ivanov', 'vasya@example.com', '+380931234567', 'Kharkiv, Central avenue 3'),
(5, 'Mykhailo Bondar', 'misha@example.com', '+380671234567', 'Dnipro, River street 7'),
(6, 'Iryna Shevchenko', 'ira@example.com', NULL, 'Poltava, Park lane 2'),
(7, 'Oleh Koval', 'oleg@example.com', '+380991112233', 'Chernihiv, Old town 9'),
(8, 'Anna Melnyk', 'anna@example.com', '+380661234567', 'Kyiv, Center 21');

INSERT INTO orders (user_id, product, amount, status) VALUES
(1, 'Laptop', 35000.00, 'paid'),
(1, 'Mouse', 500.00, 'paid'),
(1, 'Keyboard', 1200.00, 'created'),
(2, 'Book: SQL Injection', 250.00, 'paid'),
(2, 'Backpack', 900.00, 'shipped'),
(3, 'Headphones', 1800.00, 'paid'),
(4, 'Monitor', 7000.00, 'created'),
(5, 'USB Flash', 300.00, 'paid'),
(6, 'Microphone', 2200.00, 'cancelled'),
(7, 'Webcam', 1700.00, 'paid'),
(8, 'Desk lamp', 800.00, 'paid');

INSERT INTO secrets (user_id, secret_note) VALUES
(1, 'Admin main token: ADM-SECRET-TOKEN-123'),
(2, 'Katya card last4: 4242'),
(3, 'Test user debug flag: true'),
(4, 'Vasya loves SQLi demos'),
(5, 'Misha password reused on other sites'),
(6, 'Ira uses weak WiFi password'),
(7, 'Oleg keeps password on a sticker'),
(8, 'Anna is responsible manager');

CREATE USER IF NOT EXISTS 'appuser'@'localhost' IDENTIFIED BY 'AppUserP@ss';
GRANT SELECT ON sqli_demo.* TO 'appuser'@'localhost';
FLUSH PRIVILEGES;
