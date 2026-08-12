CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    product_id INT REFERENCES products(product_id),
    customer_id INT NOT NULL,
    quantity INT NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE shipments (
    shipment_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    shipment_status VARCHAR(30) NOT NULL,
    shipment_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products (product_name, price) VALUES
('Laptop', 55000.00),
('Mouse', 800.00),
('Keyboard', 1500.00),
('Headphones', 2500.00),
('Monitor', 12000.00);