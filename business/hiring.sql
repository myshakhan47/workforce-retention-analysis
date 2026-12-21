SELECT source, COUNT(*) AS applications, SUM(interview) AS interviews,
       SUM(offer) AS offers, SUM(hired) AS hires,
       ROUND(100.0*AVG(hired),1) AS hire_pct
FROM applications GROUP BY source ORDER BY hires DESC;
