-- Completed orders only. 48 hours is a hypothetical target, not a company SLA.
-- Import ../case_summary.csv into case_summary using the CSV header.
WITH completed AS (
    SELECT CASE
        WHEN credit_hold_observed = '1' AND invoice_correction_observed = '1' THEN 'Both exceptions'
        WHEN credit_hold_observed = '1' THEN 'Credit hold only'
        WHEN invoice_correction_observed = '1' THEN 'Invoice correction only'
        ELSE 'Straight-through'
    END AS variant,
    CAST(completed_cycle_hours AS REAL) AS cycle_hours
    FROM case_summary WHERE outcome = 'Completed'
),
grouped AS (
    SELECT variant, COUNT(*) AS completed_orders,
        SUM(CASE WHEN cycle_hours > 48 THEN 1 ELSE 0 END) AS late_orders,
        SUM(CASE WHEN cycle_hours > 48 THEN cycle_hours - 48 ELSE 0 END) AS excess_hours
    FROM completed GROUP BY variant
)
SELECT variant, completed_orders, late_orders,
    ROUND(100.0 * late_orders / NULLIF(completed_orders,0),1) AS late_pct,
    ROUND(excess_hours,1) AS excess_hours,
    ROUND(100.0 * excess_hours / NULLIF(SUM(excess_hours) OVER(),0),1) AS share_excess_pct
FROM grouped
ORDER BY excess_hours DESC, variant;
