SELECT customer_id,
       MIN(order_date) AS first_purchase
FROM fact_orders
GROUP BY customer_id;

SELECT
  SUM(CASE WHEN cnt > 1 THEN 1 ELSE 0 END) * 1.0 / COUNT(*) AS repeat_rate
FROM (
  SELECT customer_id, COUNT(*) AS cnt
  FROM fact_orders
  GROUP BY customer_id
) t;

SELECT customer_id,
       DATE_TRUNC('month', MIN(order_date)) AS cohort_month
FROM fact_orders
GROUP BY customer_id;


WITH cohort AS (
    SELECT customer_id,
           DATE_TRUNC('month', MIN(order_date)) AS cohort_month
    FROM fact_orders
    GROUP BY customer_id
),
activity AS (
    SELECT f.customer_id,
           DATE_TRUNC('month', f.order_date) AS order_month,
           c.cohort_month
    FROM fact_orders f
    JOIN cohort c ON f.customer_id = c.customer_id
)

SELECT cohort_month,
       order_month,
       COUNT(DISTINCT customer_id) AS active_users
FROM activity
GROUP BY 1,2
ORDER BY 1,2;