SELECT SUM(revenue) FROM fact_orders;]

SELECT COUNT(DISTINCT order_id) FROM fact_orders;

SELECT COUNT(DISTINCT customer_id) FROM fact_orders;

SELECT AVG(revenue) FROM fact_orders;

SELECT DATE_TRUNC('month', order_date) AS month,
       SUM(revenue)
FROM fact_orders
GROUP BY 1
ORDER BY 1;
