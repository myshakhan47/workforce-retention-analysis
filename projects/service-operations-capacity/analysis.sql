-- Import data.csv as fact; numeric columns must be numeric.
SELECT region, COUNT(*) AS record_count,
  SUM(scheduled_hours) AS "Scheduled hours",
  SUM(scheduled_hours)-SUM(delivered_hours) AS "Undelivered hours",
  SUM(delivered_hours)*1.0 / NULLIF(SUM(scheduled_hours),0) AS "Delivery rate",
  SUM(missed_visits)*1.0 / NULLIF(SUM(scheduled_visits),0) AS "Missed visit rate",
  SUM(overtime_hours) AS "Overtime hours"
FROM fact
GROUP BY region
ORDER BY "Scheduled hours" DESC;
