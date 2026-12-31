"""Verify synthetic UAT snapshot and reproduce the release gate (Python 3, standard library only)."""
import csv
from collections import Counter
from pathlib import Path
base=Path(__file__).parent
def read(filename):
    with (base/filename).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
requirements=read('requirements.csv')
tests=read('uat_cases.csv')
defects=read('defects.csv')
def unique(rows,key):
    result={r[key]:r for r in rows}
    assert len(result)==len(rows), f'Duplicate {key}'
    return result
r=unique(requirements,'requirement_id')
t=unique(tests,'test_id')
d=unique(defects,'defect_id')
for test in tests:
    assert test['requirement_id'] in r
    assert test['status'] in {'Pass','Fail','Blocked','Not run'}
    assert bool(test['defect_id']) == (test['status']=='Fail')
    if test['defect_id']:
        assert d[test['defect_id']]['test_id']==test['test_id']
for defect in defects:
    assert t[defect['test_id']]['defect_id']==defect['defect_id']
def state(req_id):
    states={x['status'] for x in tests if x['requirement_id']==req_id}
    for status in ['Fail','Blocked','Not run']:
        if status in states: return status
    return 'Pass' if states else 'Not run'
counts=Counter(x['status'] for x in tests)
covered=sum(any(x['requirement_id']==k for x in tests) for k in r)
must=[k for k,row in r.items() if row['moscow']=='Must']
must_pass=sum(state(k)=='Pass' for k in must)
high_open=sum(x['severity'] in {'Critical','High'} and x['status']!='Closed' for x in defects)
executed=counts['Pass']+counts['Fail']
release=must_pass==len(must) and high_open==0
assert (len(r), len(t), len(d), covered, counts['Pass'], counts['Fail'], counts['Blocked'], counts['Not run'], must_pass, len(must), high_open)==(12,24,4,12,18,4,1,1,4,8,3)
print('TRACEABILITY',covered,'/',len(r))
print('EXECUTION',executed,'/',len(t))
print('EXECUTED PASS RATE',round(100*counts['Pass']/executed,1),'%')
print('MUST PASS',must_pass,'/',len(must))
print('OPEN CRITICAL/HIGH',high_open)
print('RELEASE', 'GO' if release else 'NO-GO')
print('REQUIREMENT STATUS',Counter(state(k) for k in r))
