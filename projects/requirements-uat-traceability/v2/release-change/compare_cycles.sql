-- Compare the same 54 simulated scenarios in RC1 and RC2.
-- Both cycle and test_id identify an execution; joining on test_id matches the two cycles.
SELECT t.test_id, t.requirement_id, t.scenario, t.suite, r.moscow,
       a.status AS rc1_status, b.status AS rc2_status,
       a.defect_id AS rc1_defect, b.defect_id AS rc2_defect,
       CASE WHEN a.status <> 'Pass' AND b.status = 'Pass' THEN 'Improved to pass'
            WHEN a.status = 'Pass' AND b.status <> 'Pass' THEN 'Regression'
            WHEN a.status = b.status THEN 'Unchanged'
            ELSE 'Other status change' END AS change_type,
       COALESCE(d.severity,'') AS rc2_defect_severity,
       r.owner_role AS requirement_owner
FROM test_cases t
JOIN requirements r ON r.requirement_id=t.requirement_id
JOIN execution_history a ON a.test_id=t.test_id AND a.cycle='RC1'
JOIN execution_history b ON b.test_id=t.test_id AND b.cycle='RC2'
LEFT JOIN defect_register d ON d.defect_id=b.defect_id
ORDER BY t.test_id;
