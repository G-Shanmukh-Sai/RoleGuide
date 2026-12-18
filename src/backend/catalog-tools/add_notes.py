"""Attach curated explanations without changing roadmap IDs or scoring."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def read(name):
    return dict(line.split('|',1) for line in (root/'backend/catalog-tools'/name).read_text(encoding='utf-8').splitlines() if line.strip())
main=read('topic_notes.txt'); micro=read('micro_notes.txt')
path=root/'frontend/data/catalog.json'; roles=json.loads(path.read_text(encoding='utf-8'))
counts=[0,0]
for role in roles:
    for stage in role['stages']:
        for row in stage['rows']:
            for n in row:
                n['overview']=main[n['skill']]
                for g in n['groups']:
                    for x in g['items']:
                        # Avoid ambiguous cross-domain definitions where appropriate.
                        note=micro.get(x['title'])
                        override={('Blockchain','Transactions'):'Blockchain transactions record signed requests to change ledger state. Learn how validation, fees and confirmation affect when a transaction can be considered settled.',('Node.js','Streams'):'Node.js streams process data in chunks instead of loading an entire file or response into memory. Learn readable and writable streams and backpressure.',('Redis','Lists'):'Redis lists store ordered sequences of strings. They support efficient insertion and removal at either end, making them useful for simple queue patterns.',('Vue','Computed'):'Computed properties derive values from reactive dependencies and cache the result until those dependencies change. Use them for values that should stay in sync with state.',('Kubernetes','Secrets'):'Kubernetes Secrets store sensitive configuration separately from workload definitions. Base64 encoding alone is not encryption; restrict access and configure appropriate storage protection.'}
                        note=override.get((n['skill'],x['title']),note)
                        if note:
                            x['overview']=note; x['noteType']='explanation';counts[0]+=1
                        else:
                            related=[y['title'] for y in g['items'] if y['id']!=x['id']][:3]
                            x['overview']=f"{x['title']} belongs to the {g['title'].lower()} part of {n['skill']}. Start with its purpose, then study how it works alongside {', '.join(related)}. Use the linked guide to work through a small example and explain when you would choose this technique or concept." if related else f"Learn the purpose and typical uses of {x['title']} in {n['skill']}. Work through a small example using the linked guide and explain the result in your own words."
                            x['noteType']='study guide';counts[1]+=1
path.write_text(json.dumps(roles,ensure_ascii=False,indent=2),encoding='utf-8')
print('Curated explanation entries:',counts[0],'; contextual study notes:',counts[1])
