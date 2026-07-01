SELECT customer_id,
       SUM(revenue) AS clv
FROM fact_orders
GROUP BY customer_id;

SELECT customer_id,
       MAX(order_date) AS last_purchase,
       COUNT(*) AS frequency,
       SUM(revenue) AS monetary
FROM fact_orders
GROUP BY customer_id;

SELECT order_date,
       SUM(revenue) OVER (ORDER BY order_date) AS running_revenue
FROM fact_orders;

SELECT order_date,
       SUM(revenue) OVER (
           ORDER BY order_date
           ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
       ) AS rolling_7_day
FROM fact_orders;