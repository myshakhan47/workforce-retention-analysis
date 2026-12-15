-- Departure shares by department, omitting groups with fewer than three
-- known outcomes. Three is a demo cutoff, not a production standard.
SELECT
    department,
    COUNT(*) AS known_outcomes,
    SUM(left_company) AS departures,
    ROUND(100.0 * SUM(left_company) / COUNT(*), 1) AS departure_pct
FROM employees
WHERE department IS NOT NULL AND left_company IS NOT NULL
GROUP BY department
HAVING COUNT(*) >= 3
ORDER BY departure_pct DESC, department;
