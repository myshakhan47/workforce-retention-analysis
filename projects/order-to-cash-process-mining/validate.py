"""Reconcile the committed simulated order-to-cash event log. Standard library only."""
import csv
from datetime import datetime
from collections import defaultdict, Counter
from pathlib import Path

p=Path(__file__).parent
groups=defaultdict(list)
with (p/'event_log.csv').open(newline='') as f:
    for e in csv.DictReader(f):
        e['event_sequence']=int(e['event_sequence'])
        e['time']=datetime.fromisoformat(e['event_ts_utc'].replace('Z','+00:00'))
        groups[e['case_id']].append(e)
variants=Counter()
transitions=defaultdict(list)
durations=[]
for events in groups.values():
    events.sort(key=lambda e:e['event_sequence'])
    assert [e['event_sequence'] for e in events]==list(range(1,len(events)+1))
    assert len({e['channel'] for e in events})==1
    acts=[e['activity'] for e in events]
    assert acts[0]=='Order received' and acts[-1]=='Payment received'
    hold='Credit hold' in acts
    rework='Invoice correction' in acts
    variants['Hold + rework' if hold and rework else 'Credit hold' if hold else 'Invoice rework' if rework else 'Straight-through']+=1
    durations.append((events[-1]['time']-events[0]['time']).total_seconds()/3600)
    for a,b in zip(events,events[1:]):
        wait=(b['time']-a['time']).total_seconds()/3600
        assert wait>=0
        transitions[(a['activity'],b['activity'])].append(wait)
assert len(groups)==120 and sum(len(v) for v in groups.values())==816
assert variants=={'Straight-through':66,'Credit hold':24,'Invoice rework':18,'Hold + rework':12}
assert sum(d>48 for d in durations)==49
assert round(sum(durations)/len(durations),2)==45.28
assert round(sum(transitions[('Credit hold','Credit approved')])/36,2)==20.14
print('PASS | 120 cases | 816 events | mean 45.28h | over target 49 | 36 holds | 30 rework')
print('Variants:',dict(variants))
for (a,b),t in sorted(transitions.items(),key=lambda kv:sum(kv[1])/len(kv[1]),reverse=True):
    print(a,'->',b,':',len(t),'occurrences, mean',round(sum(t)/len(t),2),'h')
