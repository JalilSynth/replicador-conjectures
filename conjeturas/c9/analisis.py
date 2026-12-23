#!/usr/bin/env python3
"""c9: agrupaciones, extremos compartidos, marcos de lectura y horquillas."""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import collections, json, random, sys

U = json.load(open(f'{WORKDIR}/c9/unidades.json'))
units = U['units']
N = len(units)
print(f'unidades: {N}   extremos de arranque: {U["kmer_a"]} / {U["kmer_b"]}')

# ---------- 1. agrupaciones (<=2 kb entre plantillas = una sola) ----------
byc = collections.defaultdict(list)
for u in units:
    byc[(u['contig'], u['strand'])].append(u)
clusters = 0
for v in byc.values():
    v.sort(key=lambda x: x['start'])
    clusters += 1
    for a, b in zip(v, v[1:]):
        if b['start'] - a['end'] > 2000:
            clusters += 1
print(f'agrupaciones (<=2 kb): {clusters}')
print('cóntigos con plantillas:', sorted({u['contig'][-2:] for u in units}))

# ---------- 2. largo del extremo identico compartido ----------
def shared_prefix(seqs):
    n = min(len(s) for s in seqs)
    for i in range(n):
        if len({s[i] for s in seqs}) > 1:
            return i
    return n

seqs = [u['seq'] for u in units]
pre = shared_prefix(seqs)
suf = shared_prefix([s[::-1] for s in seqs])
print(f'extremo 5 idéntico en las {N}: {pre} nt    extremo 3: {suf} nt')
# por plantilla, contra el consenso de las demas (mas informativo)
def consensus(ss, k, side):
    cnt = [collections.Counter() for _ in range(k)]
    for s in ss:
        t = s[:k] if side == 5 else s[-k:]
        for i, ch in enumerate(t):
            cnt[i][ch] += 1
    return ''.join(c.most_common(1)[0][0] for c in cnt)

lens5, lens3 = [], []
c5, c3 = consensus(seqs, 40, 5), consensus(seqs, 40, 3)
for s in seqs:
    i = 0
    while i < 40 and s[i] == c5[i]:
        i += 1
    lens5.append(i)
    j = 0
    while j < 40 and s[-1 - j] == c3[-1 - j]:
        j += 1
    lens3.append(j)
med = lambda a: sorted(a)[len(a) // 2]
print(f'extremo 5 contra consenso: mediana {med(lens5)} nt (min {min(lens5)}, max {max(lens5)})')
print(f'extremo 3 contra consenso: mediana {med(lens3)} nt (min {min(lens3)}, max {max(lens3)})')

# ---------- 3. marcos de lectura ----------
STOPS = {'TAA', 'TAG', 'TGA'}
best_frame = None
for f in range(3):
    ok = sum(1 for s in seqs
             if not any(s[i:i + 3] in STOPS for i in range(f, len(s) - 2, 3)))
    print(f'marco +{f}: sin codón de paro en {ok}/{N} ({100*ok/N:.1f}%)')
    if best_frame is None or ok > best_frame[1]:
        best_frame = (f, ok)
print(f'mejor marco: +{best_frame[0]} con {best_frame[1]}/{N} = {100*best_frame[1]/N:.1f}%')

# ---------- 4. horquillas ----------
PAIR = {('A','T'),('T','A'),('G','C'),('C','G'),('G','T'),('T','G')}
STEM, LMIN, LMAX = 5, 35, 65

def hairpin(seq, max_offset):
    """tallo de 5 pb que empieza a <= max_offset nt del inicio de seq y encierra 35-65 nt"""
    for off in range(max_offset + 1):
        for loop in range(LMIN, LMAX + 1):
            i, j = off, off + STEM + loop + STEM - 1
            if j >= len(seq):
                continue
            if all((seq[i + k], seq[j - k]) in PAIR for k in range(STEM)):
                return True
    return False

W = 5 + 65 + 5 + 5   # ventana suficiente
def hp(s, mo): return hairpin(s[:W + mo], mo)

obs5 = sum(1 for u in units if hp(u['down'], 5))
obs0 = sum(1 for u in units if hp(u['down'], 0))
print(f'horquilla aguas abajo (inicio <=5 nt): {obs5}/{N} = {100*obs5/N:.1f}%')
print(f'horquilla aguas abajo (inicio exacto): {obs0}/{N} = {100*obs0/N:.1f}%')

rng = random.Random(9)
def dishuffle(s, rng):
    """barajado que conserva los dinucleotidos (Altschul-Erickson por paseo euleriano)"""
    if len(s) < 3:
        return s
    edges = collections.defaultdict(list)
    for a, b in zip(s, s[1:]):
        edges[a].append(b)
    last = s[-1]
    # arbol de ultimas aristas hacia last
    while True:
        nxt = {}
        for a, v in edges.items():
            if a != last:
                nxt[a] = rng.choice(v)
        seen, ok = set(), True
        for a in nxt:
            path, cur = set(), a
            while cur != last and cur not in seen:
                if cur in path:
                    ok = False
                    break
                path.add(cur)
                cur = nxt.get(cur)
                if cur is None:
                    ok = False
                    break
            if not ok:
                break
            seen |= path
        if ok:
            break
    out = {a: list(v) for a, v in edges.items()}
    for a, b in nxt.items():
        out[a].remove(b)
        rng.shuffle(out[a])
        out[a].append(b)
    for a in out:
        if a not in nxt:
            rng.shuffle(out[a])
    res, cur = [s[0]], s[0]
    for _ in range(len(s) - 1):
        b = out[cur].pop(0)
        res.append(b)
        cur = b
    return ''.join(res)

nsh = 10
hits = tot = 0
for u in units:
    d = u['down'][:W + 5]
    for _ in range(nsh):
        tot += 1
        hits += hp(dishuffle(d, rng), 5)
print(f'control (a) barajado dinucleótido, {nsh}/plantilla: {hits}/{tot} = {100*hits/tot:.1f}%')

upn = sum(1 for u in units if hp(u['up'][::-1], 5))
print(f'control (b) tramo aguas arriba: {upn}/{N} = {100*upn/N:.1f}%')

seqs_g = {}
k = None
for line in open(f'{WORKDIR}/c9/gen/mgbc.fna'):
    if line[0] == '>':
        k = line[1:].split()[0]
        seqs_g[k] = []
    else:
        seqs_g[k].append(line.strip().upper())
seqs_g = {k: ''.join(v) for k, v in seqs_g.items()}
big = [k for k, v in seqs_g.items() if len(v) > 2000]
hits = 0
for _ in range(1000):
    c = rng.choice(big)
    s = seqs_g[c]
    i = rng.randrange(0, len(s) - W - 10)
    hits += hp(s[i:i + W + 5], 5)
print(f'control (c) 1,000 posiciones al azar: {hits}/1000 = {100*hits/1000:.1f}%')
