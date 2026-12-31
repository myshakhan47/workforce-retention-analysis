-- SQLite: .mode csv; import each CSV with matching table name (without .csv)
SELECT cycle,status,COUNT(*) AS n FROM execution_history GROUP BY cycle,status ORDER BY cycle,status;
SELECT cycle,ROUND(100.0*SUM(CASE WHEN status='Pass' THEN 1 ELSE 0 END)/
 NULLIF(SUM(CASE WHEN status IN ('Pass','Fail') THEN 1 ELSE 0 END),0),1) AS executed_pass_pct FROM execution_history GROUP BY cycle;
WITH state AS (
 SELECT h.cycle,r.requirement_id,r.moscow,
 CASE WHEN SUM(h.status='Fail')>0 THEN 'Fail' WHEN SUM(h.status='Blocked')>0 THEN 'Blocked'
 WHEN SUM(h.status='Not run')>0 THEN 'Not run' ELSE 'Pass' END AS req_state
 FROM requirements r JOIN test_cases t USING(requirement_id) JOIN execution_history h USING(test_id)
 GROUP BY h.cycle,r.requirement_id,r.moscow
)
SELECT cycle,moscow,req_state,COUNT(*) AS n FROM state GROUP BY cycle,moscow,req_state;
SELECT h.cycle,COUNT(*) AS open_critical_high FROM execution_history h JOIN defect_register d USING(defect_id)
 WHERE h.status='Fail' AND d.severity IN ('Critical','High') GROUP BY h.cycle;
