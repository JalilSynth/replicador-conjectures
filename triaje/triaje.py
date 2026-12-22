import json, re, collections
rows=json.load(open('/home/user/work/conjectures.json'))
NUM=re.compile(r'\b(\d[\d,]*)\s*(?:of|/|out of)\s*(\d[\d,]*)\b')
PCT=re.compile(r'\b\d{1,3}(?:\.\d+)?%')
for r in rows:
    ev=r['ev_text']
    r['claims_xofy']=[f'{a} of {b}' for a,b in NUM.findall(ev)]
    r['n_claims']=len(r['claims_xofy'])+len(PCT.findall(ev))
    a=r['accs']
    r['seq_only']= (('assembly' in a or 'nuccore' in a) and 'PRIDE' not in a and 'MassIVE' not in a and 'GEO' not in a)
    r['needs_reads']='SRA_run' in a or 'ENA_analysis' in a
    r['needs_spectra']='PRIDE' in a or 'MassIVE' in a
    # cheap audit: countable claims over genome sequence, no spectra
    r['score']=r['n_claims']*(2 if r['seq_only'] else 1) - (5 if r['needs_spectra'] else 0)
json.dump(rows,open('/home/user/work/conjectures.json','w'))
print('seq_only (no spectra/GEO, has assemblies/nuccore):',sum(1 for r in rows if r['seq_only']))
print('needs spectra:',sum(1 for r in rows if r['needs_spectra']))
print('with >=3 countable claims:',sum(1 for r in rows if r['n_claims']>=3))
print('seq_only AND >=3 claims:',sum(1 for r in rows if r['seq_only'] and r['n_claims']>=3))
print()
top=sorted(rows,key=lambda r:-r['score'])[:25]
for r in top:
    print(f"[{r['id']:>4}] {r['section']:<20} claims={r['n_claims']:<3} acc={r['n_acc']:<4} {r['title'][:84]}")
