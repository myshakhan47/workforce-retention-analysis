SELECT channel, COUNT(*) AS orders,
       SUM(days>4) AS late_orders, ROUND(100.0*AVG(days>4),1) AS late_pct,
       SUM(MAX(days-4,0)) AS excess_days
FROM orders GROUP BY channel ORDER BY late_orders DESC;
