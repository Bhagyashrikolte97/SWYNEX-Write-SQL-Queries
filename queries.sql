-- Q1: Join orders with customers and products
SELECT o.order_id, c.customer_id, p.product_id, o.quantity, o.price,
       o.quantity * o.price AS revenue, o.status
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = o.product_id
ORDER BY o.order_id;

-- Q2: Revenue by customer
SELECT c.customer_id, COUNT(*) AS orders_count, SUM(o.quantity * o.price) AS revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY revenue DESC;

-- Q3: Revenue by product
SELECT p.product_id, SUM(o.quantity) AS units, SUM(o.quantity * o.price) AS revenue
FROM orders o
JOIN products p ON p.product_id = o.product_id
GROUP BY p.product_id
ORDER BY revenue DESC;

-- Q4: Revenue by status
SELECT status, COUNT(*) AS orders_count, SUM(quantity * price) AS revenue
FROM orders
GROUP BY status
ORDER BY status;

-- Q5: Closed-order revenue by customer
SELECT c.customer_id, SUM(o.quantity * o.price) AS closed_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'closed'
GROUP BY c.customer_id
ORDER BY closed_revenue DESC;
