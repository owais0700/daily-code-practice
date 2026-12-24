-- Day 1 (2026-12-23) — Top customers by total spending
--
-- Sample schema assumed:
--   customers(customer_id, name, city)
--   orders(order_id, customer_id, order_date, amount)
--
-- Question: Which 5 customers have spent the most in total,
--           and how many orders did each of them place?

SELECT
    c.customer_id,
    c.name,
    COUNT(o.order_id) AS total_orders,   -- number of orders per customer
    SUM(o.amount)     AS total_spent     -- total money spent per customer
FROM customers AS c
-- INNER JOIN: only customers who have at least one order appear.
-- (Use LEFT JOIN instead if customers with zero orders should show too.)
INNER JOIN orders AS o
    ON o.customer_id = c.customer_id
-- GROUP BY collapses each customer's orders into one row,
-- so COUNT and SUM are calculated per customer.
GROUP BY c.customer_id, c.name
-- Biggest spenders first...
ORDER BY total_spent DESC
-- ...and keep only the top 5.
LIMIT 5;

-- What I practised today:
--   * JOIN ... ON to connect two tables on a shared key
--   * GROUP BY with aggregate functions COUNT and SUM
--   * ORDER BY ... DESC with LIMIT for "top N" questions
