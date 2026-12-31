"""Reproduce synthetic release metrics and verify referential integrity. Python 3."""
import csv
from pathlib import Path
from collections import Counter
base=Path(__file__).parent
def read(name):
    with (base/name).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
def unique(rows,key):
    out={r[key]:r for r in rows}
    assert len(out)==len(rows), f'Duplicate {key}'
    return out
requirements=unique(read('requirements.csv'),'requirement_id')
tests=unique(read('test_cases.csv'),'test_id')
defects=unique(read('defect_register.csv'),'defect_id')
history=read('execution_history.csv')
assert all(t['requirement_id'] in requirements for t in tests.values())
assert len(history)==len({(h['cycle'],h['test_id']) for h in history})
assert all(h['cycle'] in ('RC1','RC2') and h['test_id'] in tests for h in history)
for h in history:
    assert h['status'] in ('Pass','Fail','Blocked','Not run')
    assert bool(h['defect_id'])==(h['status']=='Fail')
    if h['defect_id']: assert defects[h['defect_id']]['test_id']==h['test_id']
for d in defects.values():
    assert d['test_id'] in tests
    assert any(h['defect_id']==d['defect_id'] for h in history)
    current=next(h for h in history if h['cycle']=='RC2' and h['test_id']==d['test_id'])
    assert (d['status_after_rc2']=='Closed')==(current['status']=='Pass')
def analyze(cycle):
    records={x['test_id']:x for x in history if x['cycle']==cycle}
    assert set(records)==set(tests)
    counts=Counter(h['status'] for h in records.values())
    mapped={k:[t for t in tests if tests[t]['requirement_id']==k] for k in requirements}
    assert all(len(v)==3 for v in mapped.values())
    def state(k):
        s={records[t]['status'] for t in mapped[k]}
        return next((x for x in ('Fail','Blocked','Not run') if x in s),'Pass')
    must=[r for r in requirements if requirements[r]['moscow']=='Must']
    passed=sum(state(k)=='Pass' for k in must)
    unresolved=sum(h['status']=='Fail' and defects[h['defect_id']]['severity'] in ('Critical','High') for h in records.values())
    executed=counts['Pass']+counts['Fail']
    gate='GO' if passed==len(must) and unresolved==0 else 'NO-GO'
    print(cycle, 'mapped',len(mapped), 'tests',len(records),'status',dict(counts), 'executed',executed, 'pass rate',round(100*counts['Pass']/executed,1), 'Must',f'{passed}/{len(must)}','high+critical',unresolved,gate)
    return counts['Pass'],counts['Fail'],counts['Blocked'],counts['Not run'],passed,len(must),unresolved,gate
assert analyze('RC1')==(43,6,3,2,4,11,4,'NO-GO')
assert analyze('RC2')==(50,2,1,1,8,11,2,'NO-GO')
print('All referential, coverage, status and defect lifecycle checks passed.')
