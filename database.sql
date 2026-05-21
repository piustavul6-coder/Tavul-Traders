CREATE DATABASE IF NOT EXISTS inventory_db;
USE inventory_db;

CREATE TABLE user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    name VARCHAR(128) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'basic',
    password_hash VARCHAR(128) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE category (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(64) UNIQUE NOT NULL,
    description TEXT
);

CREATE TABLE supplier (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    contact VARCHAR(128),
    email VARCHAR(128),
    address TEXT
);

CREATE TABLE product (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    description TEXT,
    price FLOAT NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 5,
    category_id INT NOT NULL,
    supplier_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES category(id),
    FOREIGN KEY (supplier_id) REFERENCES supplier(id)
);

CREATE TABLE `order` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_amount FLOAT NOT NULL,
    status VARCHAR(20) DEFAULT 'completed',
    FOREIGN KEY (user_id) REFERENCES user(id)
);

CREATE TABLE order_item (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price FLOAT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES `order`(id),
    FOREIGN KEY (product_id) REFERENCES product(id)
);

INSERT INTO category (name, description) VALUES
('Stationery', 'Paper, ink, pens and stationery supplies.'),
('Electronics', 'Electronic devices for sales and distribution.');

INSERT INTO supplier (name, contact, email, address) VALUES
('Alpha Supplies', 'Sana Karia', 'sana@alpha.com', 'Port Moresby'),
('Pacific Traders', 'Moses Taur', 'moses@pacific.com', 'Downtown Port Moresby');

-- Default admin/basic users are seeded automatically when the Flask application starts.
-- If importing this SQL directly, replace the password_hash values with valid Werkzeug hashes.
INSERT INTO user (username, name, role, password_hash) VALUES
('admin', 'Admin User', 'admin', 'pbkdf2:sha256:260000$XXXXXXXXXXXX$XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'),
('basic', 'Basic Staff', 'basic', 'pbkdf2:sha256:260000$YYYYYYYYYYYY$YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY');

INSERT INTO product (name, description, price, quantity, reorder_level, category_id, supplier_id) VALUES
('Office Paper Pack', 'A4 paper pack for invoices and printouts.', 12.50, 120, 10, 1, 1),
('Wireless Mouse', 'Bluetooth mouse for staff computers.', 18.99, 45, 8, 2, 2);

INSERT INTO `order` (user_id, total_amount, status) VALUES
(2, 37.98, 'completed');

INSERT INTO order_item (order_id, product_id, quantity, price) VALUES
(1, 2, 2, 18.99);
