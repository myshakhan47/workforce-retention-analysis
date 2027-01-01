"""Reproduce the release-change comparison from committed simulated CSVs."""
import sqlite3,csv
from pathlib import Path
from collections import Counter
base=Path(__file__).parent
db=sqlite3.connect(':memory:')
for n in ('requirements','test_cases','execution_history','defect_register'):
    with (base.parent/(n+'.csv')).open(newline='',encoding='utf-8') as f:
        reader=csv.DictReader(f)
        cols=reader.fieldnames; rows=list(reader)
    db.execute('CREATE TABLE '+n+' ('+', '.join('"'+x+'" TEXT' for x in cols)+')')
    db.executemany('INSERT INTO '+n+' VALUES ('+', '.join('?' for _ in cols)+')',[tuple(r[k] for k in cols) for r in rows])
assert db.execute('SELECT COUNT(*) FROM execution_history').fetchone()[0]==108
assert db.execute('SELECT COUNT(*) FROM (SELECT cycle,test_id FROM execution_history GROUP BY cycle,test_id)').fetchone()[0]==108
result=db.execute((base/'compare_cycles.sql').read_text())
names=[x[0] for x in result.description]
rows=result.fetchall()
assert len(rows)==54 and len({r[0] for r in rows})==54
before=Counter(r[5] for r in rows); after=Counter(r[6] for r in rows)
changes=Counter(r[9] for r in rows)
assert before=={'Pass':43,'Fail':6,'Blocked':3,'Not run':2}
assert after=={'Pass':50,'Fail':2,'Blocked':1,'Not run':1}
assert changes=={'Improved to pass':8,'Regression':1,'Unchanged':45}
assert before['Pass']+changes['Improved to pass']-changes['Regression']==after['Pass']
assert [(r[0],r[6],r[8],r[10]) for r in rows if r[9]=='Regression']==[('T29','Fail','D07','Critical')]
assert [(r[0],r[6]) for r in rows if r[6]!='Pass']==[('T29','Fail'),('T38','Fail'),('T51','Not run'),('T54','Blocked')]
with (base/'test_status_changes.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(names);w.writerows(rows)
status=('Pass','Fail','Blocked','Not run')
matrix=Counter((r[5],r[6]) for r in rows)
with (base/'transition_matrix.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(('RC1 status',*status))
    for a in status:w.writerow([a,*[matrix[a,b] for b in status]])
print('PASS | matched 54 tests | 43 + 8 improvements - 1 regression = 50 passes')
print('PASS | T29 critical regression; T38 failed, T51 not run, T54 blocked')
