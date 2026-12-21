WITH buyers AS (
  SELECT buyer, COUNT(*) AS purchases, SUM(revenue) AS spend
  FROM orders GROUP BY buyer
)
SELECT CASE WHEN purchases=1 THEN 'Once' WHEN purchases=2 THEN 'Twice'
            ELSE 'Three or more' END AS frequency,
       COUNT(*) AS buyers, SUM(purchases) AS orders, SUM(spend) AS sales_usd,
       ROUND(AVG(spend),2) AS spend_per_buyer_usd
FROM buyers GROUP BY frequency ORDER BY MIN(purchases);
