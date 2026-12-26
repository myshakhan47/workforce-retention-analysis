"""Prepare title metadata and dashboard-ready aggregates from the Bansal CSV."""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

def prepare(path, out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    with open(path,encoding='utf-8-sig') as f: raw=list(csv.DictReader(f))
    seen=set(); rows=[]
    for r in raw:
        i=r['show_id'].strip()
        if not i or i in seen: continue
        seen.add(i)
        kind=r['type'].strip()
        year=int(r['release_year'])
        rating=r['rating'].strip() or 'Unspecified'
        genres=list(dict.fromkeys(g.strip() for g in r['listed_in'].split(',') if g.strip()))
        duration=re.match(r'(\d+)\s+(.*)',r['duration'].strip())
        rows.append({'Title ID':i,'Content Type':kind,'Release Year':year,'Release Decade':str(year//10*10)+'s','Age Rating':rating,
                     'Genre Tags': '|'.join(genres),'First Listed Genre':genres[0] if genres else 'Unspecified',
                     'Movie Minutes':int(duration[1]) if duration and duration[2]=='min' else '',
                     'Show Seasons':int(duration[1]) if duration and 'Season' in duration[2] else '',
                     'Country Known':int(bool(r['country'].strip())),'Added Date Known':int(bool(r['date_added'].strip()))})
    assert len(rows)==len({r['Title ID'] for r in rows})
    with open(out/'Prime_Video_Catalog.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    group=Counter((r['Content Type'],r['Release Year'],r['Age Rating'],r['Genre Tags']) for r in rows)
    data=[[*k,v] for k,v in sorted(group.items())]
    stats={'total':len(rows),'type':dict(Counter(r['Content Type'] for r in rows)),
           'country_missing':sum(not r['Country Known'] for r in rows),'added_missing':sum(not r['Added Date Known'] for r in rows),
           'rating_missing':sum(r['Age Rating']=='Unspecified' for r in rows),
           'genre':Counter(g for r in rows for g in r['Genre Tags'].split('|')).most_common(10)}
    (out/'data.json').write_text(json.dumps(data,separators=(',',':')),encoding='utf-8')
    (out/'quality.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
    print(json.dumps(stats,indent=2))
if __name__=='__main__': prepare(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '.')
