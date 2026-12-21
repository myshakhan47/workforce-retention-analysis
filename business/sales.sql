SELECT channel, COUNT(*) AS orders, SUM(revenue) AS sales_usd,
       SUM(revenue-cost) AS contribution_usd,
       ROUND(100.0*SUM(revenue-cost)/SUM(revenue),1) AS margin_pct
FROM orders GROUP BY channel ORDER BY sales_usd DESC;
