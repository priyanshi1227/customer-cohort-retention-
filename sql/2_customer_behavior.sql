SELECT customer_id,
       SUM(revenue) AS total_spent
FROM fact_orders
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

SELECT customer_id
FROM fact_orders
GROUP BY customer_id
HAVING COUNT(order_id) > 1;

SELECT customer_id,
       MAX(order_date) - MIN(order_date) AS lifetime_days
FROM fact_orders
GROUP BY customer_id;

SELECT c.customer_state,
       SUM(f.revenue)
FROM fact_orders f
JOIN dim_customers c
ON f.customer_id = c.customer_id
GROUP BY c.customer_state;
