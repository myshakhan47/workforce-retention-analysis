-- SQLite 3: import the three CSVs as requirements, uat_cases, defects with headers.
-- sqlite3 :memory:
-- .mode csv
-- .import requirements.csv requirements
-- .import uat_cases.csv uat_cases
-- .import defects.csv defects
SELECT status, COUNT(*) AS tests FROM uat_cases GROUP BY status;
SELECT COUNT(DISTINCT requirement_id) AS covered_requirements FROM uat_cases;
SELECT ROUND(100.0*SUM(CASE WHEN status='Pass' THEN 1 ELSE 0 END)/
 NULLIF(SUM(CASE WHEN status IN ('Pass','Fail') THEN 1 ELSE 0 END),0),1) AS executed_pass_pct FROM uat_cases;
WITH states AS (
 SELECT r.requirement_id,r.moscow,
 CASE WHEN SUM(CASE WHEN t.status='Fail' THEN 1 ELSE 0 END)>0 THEN 'Fail'
 WHEN SUM(CASE WHEN t.status='Blocked' THEN 1 ELSE 0 END)>0 THEN 'Blocked'
 WHEN COUNT(t.test_id)=0 OR SUM(CASE WHEN t.status='Not run' THEN 1 ELSE 0 END)>0 THEN 'Not run'
 ELSE 'Pass' END AS req_status
 FROM requirements r LEFT JOIN uat_cases t ON r.requirement_id=t.requirement_id
 GROUP BY r.requirement_id,r.moscow
)
SELECT moscow, req_status, COUNT(*) AS reqs FROM states GROUP BY moscow,req_status;
SELECT COUNT(*) AS unresolved_high_or_critical
FROM defects WHERE severity IN ('Critical','High') AND status<>'Closed';
