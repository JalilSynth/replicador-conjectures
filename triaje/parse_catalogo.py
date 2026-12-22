import json, re, os, collections
ROOT='/home/user/untrusted/conj/data'
idx=json.load(open(os.path.join(ROOT,'index.json')))
ACC=[('BioProject',r'PRJ[EDN][A-Z]\d+'),('SRA_run',r'\b[SED]RR\d{5,}\b'),('ENA_analysis',r'\bERZ\d{5,}\b'),
     ('PRIDE',r'\bPXD\d{5,}\b'),('MassIVE',r'\bMSV\d{6,}\b'),('GEO',r'\bGSE\d{4,}\b'),
     ('assembly',r'\bGC[AF]_\d{9}\.\d+\b'),('nuccore',r'\b[A-Z]{2}_?\d{6,}(?:\.\d+)?\b')]
rows=[]
for c in idx['conjectures']:
    ver=c['versions'][-1]
    p=json.load(open(os.path.join(ROOT,ver['path'])))
    blocks=p['body']['blocks']
    byl=collections.Counter(b.get('label') for b in blocks)
    text=' '.join(b.get('markdown','') for b in blocks)
    data_text=' '.join(b.get('markdown','') for b in blocks if b.get('label')=='data')
    ev_text=' '.join(b.get('markdown','') for b in blocks if b.get('label')=='evidence')
    accs={k:sorted(set(re.findall(rx,data_text))) for k,rx in ACC}
    rows.append(dict(id=c['id'], section=c['section'], title=c['title'],
        status=c['status'], topics=c['topics'],
        n_evidence=byl.get('evidence',0), n_data=byl.get('data',0),
        len_evidence=len(ev_text), accs={k:v for k,v in accs.items() if v},
        n_acc=sum(len(v) for v in accs.values()),
        data_text=data_text, ev_text=ev_text, path=ver['path']))
json.dump(rows,open('/home/user/work/conjectures.json','w'))
print('conjectures:',len(rows))
print('\nby section:')
for s,n in collections.Counter(r['section'] for r in rows).most_common(): print(f'  {s:24s} {n}')
print('\nstatus:',collections.Counter(r['status'] for r in rows))
print('\naccession types present (n conjectures):')
tot=collections.Counter()
for r in rows:
    for k in r['accs']: tot[k]+=1
for k,n in tot.most_common(): print(f'  {k:14s} {n}')
print('\nwith >=1 accession:',sum(1 for r in rows if r['n_acc']>0))
print('median evidence blocks:',sorted(r['n_evidence'] for r in rows)[len(rows)//2])
