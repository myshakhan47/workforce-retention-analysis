-- Compare departure shares among employees with known outcomes.
-- Suppress any opening department with fewer than 20 known outcomes.
SELECT
    opening_department,
    COUNT(*) AS known_outcomes,
    SUM(departed_in_quarter) AS departures,
    ROUND(100.0 * SUM(departed_in_quarter) / COUNT(*), 1) AS departure_pct
FROM cohort
WHERE opening_department IS NOT NULL AND departed_in_quarter IS NOT NULL
GROUP BY opening_department
HAVING COUNT(*) >= 20
ORDER BY 1.0 * SUM(departed_in_quarter) / COUNT(*) DESC, opening_department;
