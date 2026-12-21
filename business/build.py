"""Rebuild the fictional retailer's decision reports with Python 3 and SQLite."""
import csv
import json
import random
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent
rng = random.Random(47)
db = sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE orders(id INTEGER PRIMARY KEY, buyer INTEGER, channel TEXT,
    revenue INTEGER, cost INTEGER, days INTEGER);
CREATE TABLE applications(id INTEGER PRIMARY KEY, source TEXT,
    interview INTEGER, offer INTEGER, hired INTEGER,
    CHECK(hired <= offer AND offer <= interview));
""")
for i in range(1200):
    web = rng.random() < .6
    price = rng.randrange(45, 156) + 15 * web
    cost = round(price * rng.uniform(.63, .84)) + 13 * web
    days = rng.choice([1, 2, 2, 3, 4, 5]) + web
    db.execute('INSERT INTO orders VALUES(?,?,?,?,?,?)',
               (i, rng.randrange(650), 'Web' if web else 'Store', price, cost, days))

for i in range(600):
    source = rng.choices(['Board','Campus','Referral'], [5,3,2])[0]
    interview = int(rng.random() < {'Board':.22,'Campus':.32,'Referral':.55}[source])
    offer = interview * int(rng.random() < .45)
    hired = offer * int(rng.random() < .8)
    db.execute('INSERT INTO applications VALUES(?,?,?,?,?)',
               (i, source, interview, offer, hired))

def export(name, query):
    result = db.execute(query)
    rows = result.fetchall()
    headers = [col[0] for col in result.description]
    with (root / (name+'.csv')).open('w', newline='') as out:
        writer = csv.writer(out)
        writer.writerows([headers, *rows])
    return [headers, rows]

for table in ['orders','applications']:
    export(table, 'SELECT * FROM '+table)

reports = {}
for name in ['sales','customers','delivery','hiring']:
    reports[name] = export(name, (root / (name+'.sql')).read_text())
sales, customers, delivery, hiring = [v[1] for v in reports.values()]
assert sum(r[1] for r in sales) == sum(r[2] for r in customers) == sum(r[1] for r in delivery) == 1200
assert sum(r[2] for r in sales) == sum(r[3] for r in customers)
assert sum(r[1] for r in customers) == db.execute('SELECT COUNT(DISTINCT buyer) FROM orders').fetchone()[0]
assert sum(r[1] for r in hiring) == 600
assert all(n >= interviews >= offers >= hires for _, n, interviews, offers, hires, rate in hiring)
template = (root/'template.html').read_text()
(root/'dashboard.html').write_text(template.replace('REPORT_DATA', json.dumps(reports)))
