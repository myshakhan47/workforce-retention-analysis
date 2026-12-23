-- Import data.csv as fact; numeric columns must be numeric.
SELECT supplier, COUNT(*) AS record_count,
  SUM(invoice_amount) AS "Invoice value",
  SUM(overdue_amount) AS "Open overdue exposure",
  SUM(CASE WHEN overdue_amount > 0 THEN 1 ELSE 0 END)*1.0 / NULLIF(SUM(CASE WHEN paid=0 THEN 1 ELSE 0 END),0) AS "Overdue open invoice rate",
  AVG(CASE WHEN paid=1 THEN cycle_days END) AS "Average paid cycle days"
FROM fact
GROUP BY supplier
ORDER BY "Invoice value" DESC;
