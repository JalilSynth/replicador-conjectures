#!/usr/bin/env python3
"""c9: predice genes, ubica el hueco y busca la transcriptasa inversa y bAvd."""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import json, pyrodigal, pyhmmer
from pyhmmer.easel import TextSequence, Alphabet

g, k = {}, None
for line in open(f'{WORKDIR}/c9/gen/mgbc.fna'):
    if line[0] == '>': k = line[1:].split()[0]; g[k] = []
    else: g[k].append(line.strip().upper())
g = {k: ''.join(v) for k, v in g.items()}

orf = pyrodigal.GeneFinder()
orf.train(*[v for v in g.values() if len(v) > 20000])
genes = {}   # contig -> list of (start,end,strand,aaseq,idx)
seqs = []
abc = Alphabet.amino()
for c, s in g.items():
    gl = orf.find_genes(s)
    genes[c] = []
    for i, gene in enumerate(gl):
        aa = gene.translate()
        genes[c].append((gene.begin, gene.end, gene.strand, len(aa)))
        seqs.append(TextSequence(name=f'{c}_{i}'.encode(), sequence=aa).digitize(abc))
print('genes predichos:', sum(len(v) for v in genes.items().__iter__().__next__()[1] for _ in [0]) if False else sum(len(v) for v in genes.values()))

U = json.load(open(f'{WORKDIR}/c9/unidades.json')); units = U['units']
# coordenadas en la hebra directa del contig
lens = {c: len(s) for c, s in g.items()}
locs = []
for u in units:
    if u['strand'] == '+': a, b = u['start'], u['end']
    else: a, b = lens[u['contig']] - u['end'], lens[u['contig']] - u['start']
    locs.append((u['contig'], a, b))

print('\n-- genes largos que contienen una plantilla (candidatos a hueco) --')
for c, a, b in locs:
    for (gs, ge, st, L) in genes[c]:
        if gs - 1 <= a and b <= ge and L >= 250:
            print(f'  plantilla {c}:{a}-{b}  dentro del gen {gs}-{ge} hebra {st}, {L} aa')

hmms = {}
for pf in ('PF00078', 'PF22296'):
    with pyhmmer.plan7.HMMFile(f'{WORKDIR}/pfam/{pf}.hmm') as f:
        hmms[pf] = f.read()
print('\n-- transcriptasa inversa (PF00078) y bAvd-like (PF22296) --')
hits_by = {}
for top in pyhmmer.hmmsearch(list(hmms.values()), seqs, bit_cutoffs='gathering'):
    q = top.query.accession or top.query.name
    q = (q.decode() if isinstance(q, bytes) else str(q)).split('.')[0]
    for h in top:
        if h.included:
            nm = h.name.decode() if isinstance(h.name, bytes) else str(h.name)
            c, i = nm.rsplit('_', 1)
            gs, ge, st, L = genes[c][int(i)]
            hits_by.setdefault(q, []).append((c, gs, ge, st, L))
            print(f'  {q}: {c}:{gs}-{ge} hebra {st}, {L} aa  (bits {h.score:.1f})')
if 'PF00078' in hits_by:
    for c, gs, ge, st, L in hits_by['PF00078']:
        ds = [min(abs(gs - b), abs(a - ge)) for cc, a, b in locs if cc == c]
        if ds: print(f'  distancia de la RT a la plantilla más cercana: {min(ds)} pb')
        print('  genes vecinos:')
        for (a2, b2, s2, L2) in genes[c]:
            if abs(a2 - gs) < 4000: print(f'    {a2}-{b2} hebra {s2}, {L2} aa')
