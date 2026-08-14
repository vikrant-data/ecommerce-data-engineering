-- ==========================================
-- E-COMMERCE ANALYTICS QUERIES
-- ==========================================

-- 1. Total Customers
SELECT COUNT(*) AS total_customers
FROM customers;


-- 2. Total Orders
SELECT COUNT(*) AS total_orders
FROM orders;


-- 3. Total Revenue
SELECT SUM(total_amount) AS total_revenue
FROM orders;


-- 4. Average Order Value
SELECT ROUND(AVG(total_amount), 2) AS average_order_value
FROM orders;


-- 5. Revenue by Product
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM orders
GROUP BY product
ORDER BY total_revenue DESC;


-- 6. Top 5 Products by Revenue
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM orders
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5;


-- 7. Orders by Customer
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_spent
FROM orders
GROUP BY customer_id
ORDER BY total_spent DESC;


-- 8. Top 5 Customers by Spending
SELECT
    c.customer_id,
    c.name,
    SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
ORDER BY total_spent DESC
LIMIT 5;


-- 9. Revenue by Customer City
SELECT
    c.city,
    SUM(o.total_amount) AS total_revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY total_revenue DESC;


-- 10. Daily Revenue
SELECT
    order_date,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS daily_revenue
FROM orders
GROUP BY order_date
ORDER BY order_date;


-- 11. Monthly Revenue
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(total_amount) AS monthly_revenue
FROM orders
GROUP BY month
ORDER BY month;


-- 12. Product Quantity Sold
SELECT
    product,
    SUM(quantity) AS total_quantity_sold
FROM orders
GROUP BY product
ORDER BY total_quantity_sold DESC;


-- 13. Top 3 Products by Quantity Sold
SELECT
    product,
    SUM(quantity) AS total_quantity_sold
FROM orders
GROUP BY product
ORDER BY total_quantity_sold DESC
LIMIT 3;


-- 14. Customer Order Summary
SELECT
    c.customer_id,
    c.name,
    c.city,
    COUNT(o.order_id) AS total_orders,
    COALESCE(SUM(o.total_amount), 0) AS total_spent
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name, c.city
ORDER BY total_spent DESC;