-- Insert Customers
INSERT INTO Customers (full_name, email, city) VALUES
('John Papadopoulos', 'john@example.com', 'Athens'),
('Maria Nikolaou', 'maria@example.com', 'Thessaloniki'),
('Kostas Georgiou', 'kostas@example.com', 'Patra'),
('Eleni Dimitriou', 'eleni@example.com', 'Larisa'),
('Giannis Vasileiou', 'giannis@example.com', 'Athens');

-- Insert Products
INSERT INTO Products (name, category, price) VALUES
('Laptop', 'Electronics', 899),
('Keyboard', 'Electronics', 25),
('Mouse', 'Electronics', 18),
('Desk Chair', 'Furniture', 120),
('Monitor 24"', 'Electronics', 160),
('Coffee Machine', 'Appliances', 75);

-- Insert Orders
INSERT INTO Orders (customer_id, product_id, quantity, order_date) VALUES
(1, 1, 1, '2024-10-01'),
(1, 2, 2, '2024-10-03'),
(2, 4, 1, '2024-10-04'),
(3, 3, 3, '2024-10-05'),
(4, 5, 1, '2024-10-06'),
(5, 6, 1, '2024-10-07'),
(2, 1, 1, '2024-10-08'),
(3, 5, 1, '2024-10-09'),
(1, 3, 1, '2024-10-10'),
(4, 2, 1, '2024-10-11');
