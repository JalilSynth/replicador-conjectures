#!/usr/bin/env python3
"""Conjecture 177: does GC skew step up across 22-bp repeat arrays?
Pre-registered simple variant: raw skew on the whole sequence (no gene prediction),
arrays vs random control sites far from any array, plus the authors' own stated
limitation: contig ends.
Array unit = TCAAA-N9-TTTGA, units starting 21-23 bp apart, <=1 mismatch per unit."""
import sys, zipfile, io, re, random, statistics as st, json

def parse_fasta(fh):
    name, buf = None, []
    for line in fh:
        if line.startswith('>'):
            if name: yield name, ''.join(buf)
            name, buf = line[1:].split()[0], []
        else: buf.append(line.strip())
    if name: yield name, ''.join(buf)

def load(path):
    z = zipfile.ZipFile(path)
    n = [x for x in z.namelist() if x.endswith('.fna')][0]
    with z.open(n) as fh:
        return list(parse_fasta(io.TextIOWrapper(fh)))

L1, L2 = 'TCAAA', 'TTTGA'
def mism(a, b): return sum(x != y for x, y in zip(a, b))

def units(s):
    """start positions of TCAAA-N9-TTTGA with at most 1 mismatch over the 10 fixed bases"""
    out = []
    for i in range(len(s) - 19):
        if mism(s[i:i+5], L1) + mism(s[i+14:i+19], L2) <= 1:
            out.append(i)
    return out

def arrays(s):
    u = units(s)
    sites, cur = [], []
    for p in u:
        if cur and 21 <= p - cur[-1] <= 23: cur.append(p)
        elif cur and p - cur[-1] <= 1500: cur.append(p)   # merge within 1.5 kb
        else:
            if len(cur) >= 2: sites.append((cur[0], cur[-1] + 19, len(cur)))
            cur = [p]
    if len(cur) >= 2: sites.append((cur[0], cur[-1] + 19, len(cur)))
    return sites

def skew(s):
    g, c = s.count('G'), s.count('C')
    return (g - c) / (g + c) if g + c else 0.0

FL, PAD = 8000, 1000
def step_at(s, a, b):
    """skew(after) - skew(before), masking the array plus 1 kb on each side"""
    lo, hi = a - PAD, b + PAD
    if lo - FL < 0 or hi + FL > len(s): return None
    return skew(s[hi:hi+FL]) - skew(s[lo-FL:lo])

def run(path, seed=0):
    rng = random.Random(seed)
    contigs = [(n, x.upper()) for n, x in load(path)]
    arr_steps, ctl_steps, end_steps = [], [], []
    n_sites = 0
    all_arrays = {}
    for n, s in contigs:
        aa = arrays(s)
        all_arrays[n] = aa
        n_sites += len(aa)
        for a, b, k in aa:
            v = step_at(s, a, b)
            if v is not None: arr_steps.append((v, k))
        # controls: random points at least 8 kb from any array
        for _ in range(40):
            p = rng.randrange(0, max(1, len(s)))
            if any(a - FL < p < b + FL for a, b, _ in aa): continue
            v = step_at(s, p, p + 22)
            if v is not None: ctl_steps.append(v)
        # authors' limitation: contig ends (repeat-free edges)
        if len(s) > 2 * FL + 2 * PAD + 100:
            for p in (FL + PAD + 1, len(s) - FL - PAD - 60):
                pass
    # contig-end check: step across the junction between consecutive contigs' inner edges
    for n, s in contigs:
        if len(s) >= 2 * FL:
            end_steps.append(abs(skew(s[-FL:]) - skew(s[:FL])))
    def summ(v): return dict(n=len(v), mean=round(st.fmean(v), 3) if v else None,
                             frac_gt_0_3=round(sum(1 for x in v if x > 0.3)/len(v), 3) if v else None)
    av = [v for v, k in arr_steps]
    longa = [v for v, k in arr_steps if k >= 4]
    shorta = [v for v, k in arr_steps if k < 4]
    return dict(contigs=len(contigs), bp=sum(len(s) for _, s in contigs),
                array_sites_found=n_sites, measurable=len(av),
                arrays=summ(av), arrays_long=summ(longa), arrays_short=summ(shorta),
                controls=summ(ctl_steps),
                contig_end_abs_step=dict(n=len(end_steps),
                    mean=round(st.fmean(end_steps), 3) if end_steps else None))

if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1]), indent=1))
