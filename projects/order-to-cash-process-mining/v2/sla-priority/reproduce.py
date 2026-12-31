"""Reproduce the synthetic v2 severity vs frequency comparison from original case_summary.csv."""
import csv
import sqlite3
from pathlib import Path
base=Path(__file__).parent
with (base.parent/'case_summary.csv').open(newline='',encoding='utf-8') as file:
    reader=csv.DictReader(file)
    rows=list(reader)
    columns=reader.fieldnames
assert len(rows)==480 and len({r['case_id'] for r in rows})==480
assert {r['outcome'] for r in rows}=={'Completed','Open','Cancelled'}
assert all(r['credit_hold_observed'] in {'0','1'} and r['invoice_correction_observed'] in {'0','1'} for r in rows)
complete=[r for r in rows if r['outcome']=='Completed']
assert len(complete)==456
assert all(r['completed_cycle_hours'] and float(r['completed_cycle_hours'])>=0 for r in complete)
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE case_summary ('+', '.join('"'+n+'" TEXT' for n in columns)+')')
db.executemany('INSERT INTO case_summary VALUES ('+', '.join('?' for _ in columns)+')',[tuple(r[col] for col in columns) for r in rows])
result=db.execute((base/'priority.sql').read_text())
fields=[f[0] for f in result.description]
actual=result.fetchall()
assert sum(row[1] for row in actual)==456
assert sum(row[2] for row in actual)==sum(float(r['completed_cycle_hours'])>48 for r in complete)==189
assert sum(row[4] for row in actual)==sum(max(0,float(r['completed_cycle_hours'])-48) for r in complete)==3138
assert [(r[0],r[1],r[2],r[4]) for r in actual]==[('Credit hold only',82,75,1201),('Invoice correction only',89,82,1003),('Both exceptions',25,25,919),('Straight-through',260,7,15)]
with (base/'priority_results.csv').open('w',newline='',encoding='utf-8') as file:
    w=csv.writer(file,lineterminator='\n');w.writerow(fields);w.writerows(actual)
print('PASS | 456 completed, 189 over 48h, 3,138 descriptive excess hours')
for r in actual: print(r)
