#!/usr/bin/env python3
"""c9: horquillas en la orientación codificante (hebra reversa del escaneo)."""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import collections, json, random, sys
U = json.load(open(f'{WORKDIR}/c9/unidades.json')); units = U['units']; N = len(units)
COMP = str.maketrans('ACGT', 'TGCA')
rc = lambda s: s.translate(COMP)[::-1]
PAIR = {('A','T'),('T','A'),('G','C'),('C','G'),('G','T'),('T','G')}
STEM, LMIN, LMAX = 5, 35, 65

def hairpin(seq, max_offset):
    for off in range(max_offset + 1):
        for loop in range(LMIN, LMAX + 1):
            i, j = off, off + STEM + loop + STEM - 1
            if j >= len(seq): continue
            if all((seq[i+k], seq[j-k]) in PAIR for k in range(STEM)): return True
    return False

W = 80
def hp(s, mo): return hairpin(s[:W + mo], mo)

# aguas abajo en orientación codificante = rc del tramo 'up' del escaneo
down = [rc(u['up'])[:W + 5] for u in units]
up   = [rc(u['down'])[::-1][:W + 5] for u in units]  # aguas arriba, leído alejándose

rng = random.Random(9)
def dishuffle(s, rng):
    edges = collections.defaultdict(list)
    for a, b in zip(s, s[1:]): edges[a].append(b)
    last = s[-1]
    while True:
        nxt = {a: rng.choice(v) for a, v in edges.items() if a != last}
        ok = True
        for a in nxt:
            cur, path = a, set()
            while cur != last:
                if cur in path or cur not in nxt: ok = False; break
                path.add(cur); cur = nxt[cur]
            if not ok: break
        if ok: break
    out = {a: list(v) for a, v in edges.items()}
    for a, b in nxt.items():
        out[a].remove(b); rng.shuffle(out[a]); out[a].append(b)
    for a in out:
        if a not in nxt: rng.shuffle(out[a])
    res, cur = [s[0]], s[0]
    for _ in range(len(s) - 1):
        b = out[cur].pop(0); res.append(b); cur = b
    return ''.join(res)

g, k = {}, None
for line in open(f'{WORKDIR}/c9/gen/mgbc.fna'):
    if line[0] == '>': k = line[1:].split()[0]; g[k] = []
    else: g[k].append(line.strip().upper())
g = {k: ''.join(v) for k, v in g.items()}
big = [k for k, v in g.items() if len(v) > 2000]
rand = []
for _ in range(1000):
    c = rng.choice(big); s = g[c]; i = rng.randrange(0, len(s) - W - 10)
    rand.append(s[i:i + W + 5])

print(f'{"":38s} {"inicio<=5nt":>12s} {"inicio exacto":>14s}')
def row(lab, seqs, mo_list=(5, 0)):
    vals = []
    for mo in mo_list:
        h = sum(1 for s in seqs if hp(s, mo))
        vals.append(f'{100*h/len(seqs):.1f}% ({h}/{len(seqs)})')
    print(f'{lab:38s} {vals[0]:>12s} {vals[1]:>14s}')

row('plantillas, aguas abajo', down)
sh = [dishuffle(s, rng) for s in down for _ in range(10)]
row('(a) barajado dinucleótido x10', sh)
row('(b) aguas arriba de la plantilla', up)
row('(c) 1,000 posiciones al azar', rand)
