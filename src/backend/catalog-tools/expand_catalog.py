import json, pathlib, hashlib
root=pathlib.Path(__file__).resolve().parents[2]
p=root/'frontend/data/catalog.json'
roles=json.loads(p.read_text(encoding="utf-8"))
groups={}
for line in (root/'backend/catalog-tools/microtopics.txt').read_text(encoding="utf-8").splitlines():
    key,*parts=line.split('|'); groups[key]=[{'title':a.split(': ',1)[0],'items':a.split(': ',1)[1].split(';')} for a in parts]
# Add analyst-specific core stages; retain existing skills and requirement identifiers.
extras={
'Data Analysis Basics':('https://www.khanacademy.org/math/statistics-probability','Understanding data: Structured and unstructured data;Qualitative vs quantitative;Data quality;Business questions|Analysis types: Descriptive;Diagnostic;Predictive;Prescriptive|Workflow: Define question;Collect;Clean;Analyze;Communicate'),
'Data Collection':('https://pandas.pydata.org/docs/user_guide/io.html','Sources: CSV;Excel;JSON;SQL databases;Public APIs;Surveys|Collection quality: Sampling;Data dictionaries;Consent and privacy;Validation'),
'Data Cleaning':('https://pandas.pydata.org/docs/user_guide/missing_data.html','Quality checks: Missing values;Duplicate rows;Invalid categories;Inconsistent dates;Type mismatches|Transformations: Imputation;Text normalization;Outlier review;Standardization;Data merging;Validation rules'),
'Exploratory Analysis':('https://www.itl.nist.gov/div898/handbook/','Exploration: Summary tables;Distribution shape;Skewness;Outliers;Correlation|Comparison: Segmentation;Cross-tabulation;Group comparison;Time series trends;Seasonality'),
'Business Reporting':('https://learn.microsoft.com/training/powerplatform/power-bi','Business metrics: KPIs;Revenue;Conversion;Retention;Growth|Communication: Dashboard narrative;Executive summary;Recommendations;Limitations;Stakeholder review')}
for key,(url,spec) in extras.items(): groups[key]=[{'title':g.split(': ',1)[0],'items':g.split(': ',1)[1].split(';')} for g in spec.split('|')]
for r in roles:
    if r['id']=='data':
        old={n['skill']:n for s in r['stages'] for row in s['rows'] for n in row}
        for k,(url,_) in extras.items(): old[k]={'skill':k,'level':2,'optional':False,'resource':url,'subtopics':[]}
        r['stages']=[{'title':t,'rows':[[old[k] for k in row.split('+')] for row in seq.split(',')]} for t,seq in [('Understand analytics','Data Analysis Basics'),('Build foundations','Excel,SQL,Statistics,Python'),('Collect and prepare data','Data Collection,Data Cleaning,Pandas,NumPy,Data Modeling'),('Explore and communicate','Exploratory Analysis,Visualization,Power BI,Product Analytics,Business Reporting')]]
    for s in r['stages']:
        for row in s['rows']:
            for n in row:
                assert n['skill'] in groups,n['skill']
                n['groups']=[{'title':g['title'],'items':[{'id':'micro-'+hashlib.sha256((n['skill']+'|'+g['title']+'|'+t).encode()).hexdigest()[:20],'title':t} for t in g['items']]} for g in groups[n['skill']]]
                n['subtopics']=[x['title'] for g in n['groups'] for x in g['items']]
p.write_text(json.dumps(roles,ensure_ascii=False,indent=2),encoding='utf-8')
with (root/'backend/data/requirements.tsv').open('w',encoding='utf-8') as f, (root/'backend/data/microprogress.tsv').open('w',encoding='utf-8') as m:
    for r in roles:
        seen=set()
        for s in r['stages']:
            for row in s['rows']:
                for n in row:
                    f.write('\t'.join([r['id'],n['skill'],str(n['level']),'1' if n['optional'] else '3'])+'\n')
                    for g in n['groups']:
                        for x in g['items']:
                            if x['id'] not in seen: m.write(r['id']+'\t'+x['id']+'\n');seen.add(x['id'])
print('roles',len(roles),'main/related topics',sum(len(row) for r in roles for s in r['stages'] for row in s['rows']),'micro entries',sum(len(g['items']) for r in roles for s in r['stages'] for row in s['rows'] for n in row for g in n['groups']))
