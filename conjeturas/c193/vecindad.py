#!/usr/bin/env python3
"""c193: vecindad del locus del ARNt supresor en los 9 genomas semilla."""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import collections, glob, json, os, statistics, sys
import pyrodigal, pyhmmer
from pyhmmer.easel import TextSequence, Alphabet
sys.path.insert(0, f'{WORKDIR}/c193/code')
from locus import load_fna, uga_rich_frames, rc, STOPS

EX = f'{WORKDIR}/c193/ex'
TR = f'{WORKDIR}/c193/trna'
abc = Alphabet.amino()
with pyhmmer.plan7.HMMFile(f'{WORKDIR}/pfam/PF00636.hmm') as f:
    HMM = f.read()

def trnas(acc):
    out = []
    for line in open(f'{TR}/{acc}.out').read().splitlines()[3:]:
        f = [x.strip() for x in line.split('\t')]
        if len(f) < 6:
            continue
        a, b = int(f[2]), int(f[3])
        out.append({'contig': f[0], 'start': min(a, b), 'end': max(a, b),
                    'type': f[4], 'anticodon': f[5]})
    return out

rows = []
for fna in sorted(glob.glob(f'{EX}/*.fna')):
    acc = os.path.basename(fna)[:-4]
    seqs = load_fna(fna)
    orf = pyrodigal.GeneFinder()
    big = [v for v in seqs.values() if len(v) > 20000] or list(seqs.values())
    orf.train(*big)
    pred = {c: orf.find_genes(s) for c, s in seqs.items()}

    # RNasa III por Pfam
    prot, idx = [], []
    for c, gl in pred.items():
        for i, g in enumerate(gl):
            prot.append(TextSequence(name=f'{c}|{i}'.encode(), sequence=g.translate()).digitize(abc))
            idx.append((c, i))
    rnase = set()
    for top in pyhmmer.hmmsearch([HMM], prot, bit_cutoffs='gathering'):
        for h in top:
            nm = h.name.decode() if isinstance(h.name, bytes) else str(h.name)
            c, i = nm.rsplit('|', 1)
            rnase.add((c, int(i)))

    tr = trnas(acc)
    sup = [t for t in tr if t['anticodon'] == 'TCA']
    for L in sup:
        c, a, b = L['contig'], L['start'], L['end']
        s = seqs[c]
        d = lambda x, y: 0 if (x <= b and a <= y) else min(abs(x - b), abs(a - y))
        # RNasa III a <=1.5 kb
        r3 = [(pred[c][i].begin, pred[c][i].end) for (cc, i) in rnase
              if cc == c and d(pred[c][i].begin, pred[c][i].end) <= 1500]
        # segundo ARNt UCG/CCG a <=6 kb
        sec = [t for t in tr if t['contig'] == c and t is not L
               and t['anticodon'] in ('TCG', 'CCG') and d(t['start'], t['end']) <= 6000]
        # marcos ricos en UGA
        ordinary = [(g.begin - 1, g.end) for g in pred[c]]
        rich = uga_rich_frames(s, ordinary)
        near = [x for x in rich if d(x['start'], x['end']) <= 6000]
        # genes ordinarios a <=10 kb y su codon de paro
        e = collections.Counter(); gc3n = []
        for g in pred[c]:
            if d(g.begin, g.end) > 10000:
                continue
            stop = s[g.end - 3:g.end] if g.strand == 1 else rc(s[g.begin - 1:g.begin + 2])
            e[stop] += 1
            sq = g.sequence()
            cods = [sq[i:i+3] for i in range(0, len(sq) - 2, 3)]
            if len(cods) >= 50:
                gc3n.append(sum(1 for x in cods if x[2] in 'GC') / len(cods))
        tot = sum(e[x] for x in STOPS)
        rows.append({
            'acc': acc, 'contig': c, 'ini': a, 'fin': b, 'tipo': L['type'],
            'len_contig': len(s),
            'rnaseIII_1.5kb': len(r3), 'segundo_arnt': [t['anticodon'] for t in sec],
            'ricos_6kb': len(near),
            'ricos_6kb_det': [(x['ncod'], x['nuga'], round(x['gc3'], 3)) for x in near],
            'genes_10kb': tot, 'UGA_10kb': e['TGA'],
            'frac_UGA_10kb': round(e['TGA'] / tot, 3) if tot else None,
            'gc3_vecinos': round(statistics.median(gc3n), 3) if gc3n else None,
            'gc3_ricos': round(statistics.median([x['gc3'] for x in near]), 3) if near else None,
        })
json.dump(rows, open(f'{WORKDIR}/c193/vecindad.json', 'w'), indent=1)
hdr = ('acc', 'tipo', 'rnaseIII_1.5kb', 'segundo_arnt', 'ricos_6kb', 'genes_10kb',
       'frac_UGA_10kb', 'gc3_vecinos', 'gc3_ricos')
print('\t'.join(hdr))
for r in rows:
    print('\t'.join(str(r[k]) for k in hdr))
