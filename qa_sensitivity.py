import csv, sqlite3
from pathlib import Path
root = Path(__file__).resolve().parent
with (root / 'fictional_cohort.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({r['employee_id'] for r in rows}) == 320
assert all(r['departed_in_quarter'] in ('0','1','') for r in rows)
assert sum(not r['opening_department'] for r in rows) == 4
assert sum(bool(r['opening_department']) and not r['departed_in_quarter'] for r in rows) == 9
db=sqlite3.connect(':memory:')
db.executescript((root/'case_study_schema.sql').read_text())
db.executemany('INSERT INTO cohort VALUES (?,?,?)',[(int(r['employee_id']),r['opening_department'] or None,int(r['departed_in_quarter']) if r['departed_in_quarter'] else None) for r in rows])
base=(root/'case_study.sql').read_text()
assert 'HAVING COUNT(*) >= 20' in base
for threshold in (10,20,30):
    result=db.execute(base.replace('HAVING COUNT(*) >= 20','HAVING COUNT(*) >= ?',1),(threshold,)).fetchall()
    assert len(result) == (5 if threshold==10 else 4)
    if threshold==10:
        assert ('People', 15, 3, 20.0) in result
    print(threshold,result)
