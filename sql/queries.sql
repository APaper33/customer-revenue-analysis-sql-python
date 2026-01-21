-- Total revenue per customer
SELECT
    c.customer_id,
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.country
ORDER BY total_revenue DESC;
