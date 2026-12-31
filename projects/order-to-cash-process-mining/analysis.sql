-- SQLite 3.25+; import event_log.csv into events with header row.
-- In sqlite3 CLI: .mode csv, then .import event_log.csv events
-- All times in UTC. 48 hours is a hypothetical internal target.
CREATE TEMP VIEW cases AS
SELECT case_id, MIN(channel) AS channel,
  24.0*(julianday(MAX(event_ts_utc))-julianday(MIN(event_ts_utc))) AS hours,
  MAX(activity='Credit hold') AS credit_hold,
  MAX(activity='Invoice correction') AS invoice_rework
FROM events GROUP BY case_id;

-- Case-based metrics (not event counts). Round only display, guard floating precision.
SELECT COUNT(*) AS completed_cases, ROUND(AVG(hours),2) AS mean_hours,
 SUM(ROUND(hours,6)>48) AS over_48_hours,
 SUM(credit_hold) AS hold_cases, SUM(invoice_rework) AS rework_cases
FROM cases;

-- Four mutually exclusive paths.
SELECT CASE WHEN credit_hold AND invoice_rework THEN 'Hold + rework'
 WHEN credit_hold THEN 'Credit hold' WHEN invoice_rework THEN 'Invoice rework'
 ELSE 'Straight-through' END AS variant, COUNT(*) AS orders, ROUND(AVG(hours),2) AS mean_hours
FROM cases GROUP BY variant ORDER BY orders DESC;

-- Directly-follows transition wait: occurrence level, not a case-level KPI.
WITH ordered AS (
 SELECT case_id, activity, event_ts_utc,
 LAG(activity) OVER(PARTITION BY case_id ORDER BY CAST(event_sequence AS INTEGER)) AS previous_activity,
 LAG(event_ts_utc) OVER(PARTITION BY case_id ORDER BY CAST(event_sequence AS INTEGER)) AS previous_ts
 FROM events
)
SELECT previous_activity, activity, COUNT(*) AS occurrences,
 ROUND(AVG(24.0*(julianday(event_ts_utc)-julianday(previous_ts))),2) AS avg_wait_hours,
 ROUND(SUM(24.0*(julianday(event_ts_utc)-julianday(previous_ts))),2) AS total_wait_hours
FROM ordered WHERE previous_ts IS NOT NULL
GROUP BY previous_activity, activity ORDER BY avg_wait_hours DESC;

SELECT channel,COUNT(*) AS orders,ROUND(AVG(hours),2) AS avg_hours,
 SUM(ROUND(hours,6)>48) AS late_orders
FROM cases GROUP BY channel ORDER BY channel;
