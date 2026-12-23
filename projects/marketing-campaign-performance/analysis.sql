-- Import data.csv as fact; numeric columns must be numeric.
SELECT channel, COUNT(*) AS record_count,
  SUM(revenue) AS "Revenue",
  SUM(spend) AS "Spend",
  SUM(revenue)*1.0 / NULLIF(SUM(spend),0) AS "ROAS",
  SUM(spend)*1.0 / NULLIF(SUM(customers),0) AS "CAC",
  SUM(clicks)*1.0 / NULLIF(SUM(impressions),0) AS "CTR"
FROM fact
GROUP BY channel
ORDER BY "Revenue" DESC;
