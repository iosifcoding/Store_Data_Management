-- 1. All customers
SELECT * FROM Customers;

-- 2. Products with price > 20
SELECT * FROM Products WHERE price > 20;

-- 3. Count of all orders
SELECT COUNT(*) AS total_orders FROM Orders;

-- 4. Customers with their orders
SELECT Customers.full_name, Orders.id AS order_id, Orders.order_date
FROM Customers
JOIN Orders ON Customers.id = Orders.customer_id;

-- 5. Orders with product details
SELECT Orders.id, Products.name, Products.price, Orders.quantity
FROM Orders
JOIN Products ON Orders.product_id = Products.id;

-- 6. Total amount spent by each customer
SELECT Customers.full_name,
       SUM(Products.price * Orders.quantity) AS total_spent
FROM Orders
JOIN Customers ON Orders.customer_id = Customers.id
JOIN Products ON Orders.product_id = Products.id
GROUP BY Customers.id;

-- 7. Most expensive product
SELECT * FROM Products
ORDER BY price DESC
LIMIT 1;

-- 8. Orders of a specific customer
SELECT * FROM Orders WHERE customer_id = 1;

-- 9. Total revenue
SELECT SUM(Products.price * Orders.quantity) AS total_revenue
FROM Orders
JOIN Products ON Orders.product_id = Products.id;

-- 10. Most popular product
SELECT Products.name,
       COUNT(Orders.product_id) AS total_orders
FROM Orders
JOIN Products ON Orders.product_id = Products.id
GROUP BY Products.id
ORDER BY total_orders DESC
LIMIT 1;
