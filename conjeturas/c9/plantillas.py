#!/usr/bin/env python3
"""c9: busca de cero las unidades de plantilla por sus dos extremos de 10 nt.

Criterio en conjeturas/c9/CRITERIO.md (commit e238d99, anterior a este codigo).
"""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import collections, json, sys

K = 10
MINCOUNT = 20
LO, HI = 150, 300
COMP = str.maketrans('ACGTN', 'TGCAN')


def load(path):
    seqs, k = {}, None
    for line in open(path):
        if line[0] == '>':
            k = line[1:].split()[0]
            seqs[k] = []
        else:
            seqs[k].append(line.strip().upper())
    return {k: ''.join(v) for k, v in seqs.items()}


def rc(s):
    return s.translate(COMP)[::-1]


def main(fasta):
    seqs = load(fasta)
    # 1. contar 10-meros en las dos hebras (canonizando por hebra directa del contig)
    pos = collections.defaultdict(list)   # kmer -> [(contig, strand, i)]
    for c, s in seqs.items():
        r = rc(s)
        n = len(s)
        for i in range(n - K + 1):
            w = s[i:i + K]
            if 'N' not in w:
                pos[w].append((c, '+', i))
        for i in range(n - K + 1):
            w = r[i:i + K]
            if 'N' not in w:
                pos[w].append((c, '-', i))   # i es coordenada en la hebra reversa
    hot = {w: p for w, p in pos.items() if len(p) >= MINCOUNT}
    print(f'10-meros con >= {MINCOUNT} apariciones: {len(hot)}', file=sys.stderr)

    # 2. para cada par (a,b) de 10-meros calientes, contar unidades a...b separadas LO-HI
    #    en la misma hebra y contig
    byloc = collections.defaultdict(list)  # (contig,strand) -> [(i,kmer)]
    for w, p in hot.items():
        for c, st, i in p:
            byloc[(c, st)].append((i, w))
    for v in byloc.values():
        v.sort()

    pairs = collections.Counter()
    units = collections.defaultdict(list)
    for key, v in byloc.items():
        for ai in range(len(v)):
            i, a = v[ai]
            for bj in range(ai + 1, len(v)):
                j, b = v[bj]
                d = j - i
                if d < LO:
                    continue
                if d > HI:
                    break
                pairs[(a, b)] += 1
                units[(a, b)].append((key[0], key[1], i, j))
    if not pairs:
        print('sin pares', file=sys.stderr)
        return
    best, n = pairs.most_common(1)[0]
    print(f'mejor par: {best[0]} ... {best[1]}  unidades={n}', file=sys.stderr)
    for p, c in pairs.most_common(6):
        print(f'   {p[0]} {p[1]} {c}', file=sys.stderr)

    out = []
    for c, st, i, j in sorted(units[best]):
        s = seqs[c] if st == '+' else rc(seqs[c])
        out.append({'contig': c, 'strand': st, 'start': i, 'end': j + K,
                    'len': j + K - i, 'seq': s[i:j + K],
                    'down': s[j + K:j + K + 200], 'up': s[max(0, i - 200):i]})
    json.dump({'kmer_a': best[0], 'kmer_b': best[1], 'units': out},
              open(f'{WORKDIR}/c9/unidades.json', 'w'))
    print(f'unidades guardadas: {len(out)}')
    ls = sorted(u['len'] for u in out)
    print('largo mediano', ls[len(ls) // 2], 'min', ls[0], 'max', ls[-1])


if __name__ == '__main__':
    main(sys.argv[1])
