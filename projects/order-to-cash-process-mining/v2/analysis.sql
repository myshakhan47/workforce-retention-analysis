-- Import all monthly CSVs (headers removed) into an events table:
-- CREATE TABLE events(case_id TEXT,channel TEXT,priority TEXT,outcome TEXT,event_sequence INTEGER,activity TEXT,event_ts_utc TEXT);
-- validate.py performs the import automatically and runs this SQL.
-- Date field is simulated UTC; window cohort is first event month.
CREATE TEMP VIEW case_metrics AS
SELECT case_id,MIN(channel) AS channel,MIN(priority) AS priority,MIN(outcome) AS outcome,
 SUBSTR(MIN(event_ts_utc),1,7) AS cohort_month,
 CASE WHEN MIN(outcome)='Completed' THEN 24.0*(julianday(MAX(event_ts_utc))-julianday(MIN(event_ts_utc))) END AS cycle_hours,
 MAX(activity='Credit hold') AS hold,MAX(activity='Invoice correction') AS rework
FROM events GROUP BY case_id;
CREATE TEMP VIEW segment_month AS
SELECT cohort_month,COUNT(*) AS all_orders,SUM(outcome='Completed') AS completed,SUM(outcome='Open') AS open,SUM(outcome='Cancelled') AS cancelled,
 ROUND(AVG(cycle_hours),2) AS mean_completed_hours,SUM(outcome='Completed' AND ROUND(cycle_hours,6)>48) AS over_48
FROM case_metrics GROUP BY cohort_month;
CREATE TEMP VIEW transition_wait AS
WITH ordered AS (
 SELECT case_id,outcome,activity,event_ts_utc,
 LAG(activity) OVER(PARTITION BY case_id ORDER BY event_sequence) AS previous_activity,
 LAG(event_ts_utc) OVER(PARTITION BY case_id ORDER BY event_sequence) AS previous_ts
 FROM events
)
SELECT previous_activity,activity,COUNT(*) AS occurrences,
 ROUND(AVG(24.0*(julianday(event_ts_utc)-julianday(previous_ts))),2) AS avg_hours
FROM ordered WHERE outcome='Completed' AND previous_ts IS NOT NULL GROUP BY previous_activity,activity;
SELECT * FROM segment_month ORDER BY cohort_month;
SELECT channel,COUNT(*) AS all_orders,SUM(outcome='Completed') AS completed,
 ROUND(AVG(cycle_hours),2) AS mean_completed_hours,SUM(outcome='Completed' AND ROUND(cycle_hours,6)>48) AS over_48
FROM case_metrics GROUP BY channel;
SELECT * FROM transition_wait ORDER BY avg_hours DESC;
