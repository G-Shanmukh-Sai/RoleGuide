from pathlib import Path
import json
root=Path(__file__).resolve().parents[2]
roles=json.loads((root/'frontend/data/catalog.json').read_text(encoding='utf-8'))
blocks=(root/'backend/catalog-tools/role_careers.txt').read_text(encoding='utf-8').strip().split('\n@')
content={}
for block in blocks:
    lines=block.lstrip('@').splitlines()
    rid,overview,responsibilities,work,*ideas=lines
    assert rid not in content and len(ideas)==9,(rid,len(ideas))
    projects=[]
    for i,line in enumerate(ideas):
        title,description,technologies=line.split('|')
        projects.append(dict(title=title,description=description,technologies=technologies.split(', '),level=['Beginner','Intermediate','Advanced'][i//3]))
    content[rid]=dict(overview=overview,responsibilities=responsibilities.split(';'),work=work,ideas=projects)
assert set(content)=={r['id'] for r in roles}
for r in roles:r['career']=content[r['id']]
(root/'frontend/data/catalog.json').write_text(json.dumps(roles,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'{len(roles)} roles, {sum(len(r["career"]["ideas"]) for r in roles)} project ideas')
