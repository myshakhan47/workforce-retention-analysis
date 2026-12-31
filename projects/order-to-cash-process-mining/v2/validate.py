"""Reproduce v2 metrics from six monthly CSVs. Python standard library only."""
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime
import csv, statistics, sqlite3

p=Path(__file__).parent
cases=defaultdict(list)
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE events(case_id TEXT,channel TEXT,priority TEXT,outcome TEXT,event_sequence INTEGER,activity TEXT,event_ts_utc TEXT)')
for source in sorted((p/'data').glob('events_*.csv')):
    with source.open(newline='') as handle:
        for e in csv.DictReader(handle):
            seq=int(e['event_sequence'])
            t=datetime.fromisoformat(e['event_ts_utc'].replace('Z','+00:00'))
            cases[e['case_id']].append((seq,t,e['activity'],e['channel'],e['priority'],e['outcome']))
            db.execute('INSERT INTO events VALUES(?,?,?,?,?,?,?)',(e['case_id'],e['channel'],e['priority'],e['outcome'],seq,e['activity'],e['event_ts_utc']))
assert len(cases)==480 and sum(map(len,cases.values()))==3180
outcomes=Counter()
variants=Counter()
edges=defaultdict(list)
times=[]
segments=defaultdict(list)
for cid,ev in cases.items():
    ev.sort()
    assert [e[0] for e in ev]==list(range(1,len(ev)+1))
    assert len({e[3:] for e in ev})==1
    assert ev==sorted(ev,key=lambda x:(x[1],x[0]))
    assert ev[0][2]=='Order received'
    ch,pri,out=ev[0][3:]
    acts=[e[2] for e in ev]
    assert (out=='Completed')==(acts[-1]=='Payment received')
    assert (out=='Cancelled')==(acts[-1]=='Order cancelled')
    outcomes[out]+=1
    hold='Credit hold' in acts
    rw='Invoice correction' in acts
    cycle=(ev[-1][1]-ev[0][1]).total_seconds()/3600 if out=='Completed' else None
    for dim,key in [('month',ev[0][1].strftime('%Y-%m')),('channel',ch),('priority',pri)]:
        segments[(dim,key)].append((out,cycle,hold,rw))
    if cycle is None: continue
    times.append(cycle)
    variants[(hold,rw)]+=1
    for a,b in zip(ev,ev[1:]):
        edges[(a[2],b[2])].append((b[1]-a[1]).total_seconds()/3600)
assert outcomes=={'Completed':456,'Open':12,'Cancelled':12}
assert len(times)==456 and round(statistics.mean(times),2)==48.42 and statistics.median(times)==44
assert sum(t>48 for t in times)==189
assert variants=={(False,False):260,(True,False):82,(False,True):89,(True,True):25}
assert round(statistics.mean(edges['Credit hold','Credit approved']),2)==26.47
with (p/'segment_summary.csv').open(newline='') as handle:
    for row in csv.DictReader(handle):
        all_rows=segments[row['segment'],row['group']]
        complete=[x for x in all_rows if x[0]=='Completed']
        observed=[len(all_rows),len(complete),sum(x[0]=='Open' for x in all_rows),sum(x[0]=='Cancelled' for x in all_rows),
          round(statistics.mean(x[1] for x in complete),2),sum(x[1]>48 for x in complete),sum(x[2] for x in complete),sum(x[3] for x in complete)]
        expected=[float(row[k]) for k in ('all_cases','completed','open','cancelled','mean_completed_cycle_hours','over_48_hours','credit_hold_completed','invoice_rework_completed')]
        assert observed==expected,(row,observed)
with (p/'transition_summary.csv').open(newline='') as handle:
    for row in csv.DictReader(handle):
        e=edges[tuple(row['transition'].split(' → '))]
        assert len(e)==int(row['completed_occurrences']) and round(statistics.mean(e),2)==float(row['mean_hours']) and sum(e)==int(row['total_hours'])
db.executescript((p/'analysis.sql').read_text())
row=db.execute('SELECT COUNT(*),ROUND(AVG(cycle_hours),2),SUM(ROUND(cycle_hours,6)>48),SUM(hold),SUM(rework) FROM case_metrics WHERE outcome="Completed"').fetchone()
assert row==(456,48.42,189,107,114),row
print('PASS | 480 cases | 3,180 events | 456 completed / 12 open / 12 cancelled | mean 48.42h | 189 over target')
print('PASS | all segment and transition summary rows | SQLite case metrics')
