import csv, sqlite3
from pathlib import Path
root=Path(__file__).parent
with (root/'data.csv').open() as f:
    raw=list(csv.DictReader(f))
assert len(raw)==192
fields=list(raw[0]); numeric=["spend","impressions","clicks","leads","customers","revenue"]
con=sqlite3.connect(':memory:')
con.execute('CREATE TABLE fact ('+', '.join(f'{k} '+('INTEGER' if k in numeric else 'TEXT') for k in fields)+')')
con.executemany('INSERT INTO fact VALUES ('+','.join('?' for _ in fields)+')', [tuple(r[k] for k in fields) for r in raw])
with (root/'summary.csv').open() as f:
    expected={r['group']:r for r in csv.DictReader(f)}
for group,value,ratio,n in con.execute('SELECT channel, SUM(revenue), SUM(revenue)*1.0 / NULLIF(SUM(spend),0), COUNT(*) FROM fact GROUP BY channel'):
    row=expected[group]
    assert value==int(row['primary_value']) and abs(ratio-float(row['ratio']))<1e-6 and n==int(row['row_count'])
print('Verified group totals and ratios against summary.csv')
for result in con.execute((root/'analysis.sql').read_text()): print(result)
