"""Add stable, curated child lessons to the existing V4 catalog; preserve old IDs."""
import json, hashlib, re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
path=root/'frontend/data/catalog.json'; roles=json.loads(path.read_text(encoding='utf-8'))
lessons={}
for line in (root/'backend/catalog-tools/lesson_details.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.startswith('#'): continue
    key, raw=line.split('|',1)
    assert key not in lessons,key
    parts=[x.split('~',1) for x in re.split(r';(?=[^;~]+~)',raw)]
    assert all(len(x)==2 and x[0] and x[1] for x in parts),key
    lessons[key]=parts
matched=set(); count=0; coverage={}; total_micro=0
with (root/'backend/data/microprogress.tsv').open('w',encoding='utf-8') as f:
    for r in roles:
        seen=set(); rc=0
        for s in r['stages']:
            for row in s['rows']:
                for n in row:
                    for g in n['groups']:
                        for x in g['items']:
                            total_micro+=1
                            k=n['skill']+' / '+x['title']; x['children']=[]
                            if k in lessons:
                                matched.add(k)
                                for title,overview in lessons[k]:
                                    cid='micro-lesson-'+hashlib.sha256((x['id']+'|'+title).encode()).hexdigest()[:20]
                                    x['children'].append({'id':cid,'title':title,'overview':overview,'noteType':'explanation'})
                                    count+=1; rc+=1
                            for item in [x,*x['children']]:
                                assert item['id'] not in seen,(r['id'],item['id'])
                                seen.add(item['id']);f.write(r['id']+'\t'+item['id']+'\n')
        coverage[r['id']]=rc
assert matched==set(lessons),set(lessons)-matched
assert all(coverage.values()),coverage
path.write_text(json.dumps(roles,ensure_ascii=False,indent=2),encoding='utf-8')
print('Expanded parent concepts:',len(matched),'new distinct lesson definitions:',sum(map(len,lessons.values())),'lesson entries:',count,'existing micro entries:',total_micro,'coverage:',coverage)
