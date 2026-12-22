#!/usr/bin/env python3
"""Conjecture 177, published method as closely as I can get it with public tools:
GC skew at fourfold-degenerate codon positions, 8 kb before vs after each masked
22-bp repeat array, with and without correction for the strand of each gene.
Genes predicted with pyrodigal (Prodigal), arrays detected as in the paper's note."""
import sys, zipfile, io, json, random, statistics as st
import pyrodigal

FOURFOLD = {'CT','GT','TC','CC','AC','GC','CG','GG'}   # first two bases of 4-fold codon families
L1, L2, FL, PAD = 'TCAAA', 'TTTGA', 8000, 1000
COMP = str.maketrans('ACGT', 'TGCA')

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
        return [(a, b.upper()) for a, b in parse_fasta(io.TextIOWrapper(fh))]

def mism(a, b): return sum(x != y for x, y in zip(a, b))

def arrays(s):
    u = [i for i in range(len(s)-19)
         if mism(s[i:i+5], L1) + mism(s[i+14:i+19], L2) <= 1]
    sites, cur = [], []
    for p in u:
        if cur and (21 <= p-cur[-1] <= 23 or p-cur[-1] <= 1500): cur.append(p)
        else:
            if len(cur) >= 2: sites.append((cur[0], cur[-1]+19, len(cur)))
            cur = [p]
    if len(cur) >= 2: sites.append((cur[0], cur[-1]+19, len(cur)))
    return sites

def fourfold_sites(seq, genes):
    """-> list of (position, base_as_on_plus_strand, strand) for 4-fold third positions"""
    out = []
    for g in genes:
        if g.strand == 1:
            cds = seq[g.begin-1:g.end]
            for k in range(0, len(cds)-2, 3):
                if cds[k:k+2] in FOURFOLD:
                    out.append((g.begin-1+k+2, cds[k+2], 1))
        else:
            cds = seq[g.begin-1:g.end].translate(COMP)[::-1]
            for k in range(0, len(cds)-2, 3):
                if cds[k:k+2] in FOURFOLD:
                    pos = g.end - 1 - (k+2)          # plus-strand coordinate
                    out.append((pos, seq[pos], -1))
    return sorted(out)

def skew_window(sites, lo, hi, correct):
    g = c = 0
    for pos, b, strand in sites:
        if pos < lo: continue
        if pos >= hi: break
        if correct and strand == -1:
            b = b.translate(COMP)
        if b == 'G': g += 1
        elif b == 'C': c += 1
    return (g-c)/(g+c) if g+c else None

def step(sites, s, a, b, correct):
    lo, hi = a-PAD, b+PAD
    if lo-FL < 0 or hi+FL > len(s): return None
    x = skew_window(sites, lo-FL, lo, correct)
    y = skew_window(sites, hi, hi+FL, correct)
    return None if x is None or y is None else y-x

def summ(v):
    return dict(n=len(v), mean=round(st.fmean(v), 3) if v else None,
                frac_gt_0_3=round(sum(1 for x in v if x > 0.3)/len(v), 3) if v else None)

def run(path, seed=0):
    rng = random.Random(seed)
    contigs = load(path)
    orf = pyrodigal.GeneFinder(meta=False)
    orf.train(*[s for _, s in contigs])
    res = {}
    for correct in (True, False):
        arr, ctl, longa, shorta = [], [], [], []
        n_sites = n_genes = 0
        for name, s in contigs:
            genes = orf.find_genes(s)
            n_genes += len(genes)
            sites = fourfold_sites(s, genes)
            aa = arrays(s); n_sites += len(aa)
            for a, b, k in aa:
                v = step(sites, s, a, b, correct)
                if v is None: continue
                arr.append(v); (longa if k >= 4 else shorta).append(v)
            for _ in range(40):
                p = rng.randrange(0, max(1, len(s)))
                if any(a-FL < p < b+FL for a, b, _ in aa): continue
                v = step(sites, s, p, p+22, correct)
                if v is not None: ctl.append(v)
        res['strand_corrected' if correct else 'uncorrected'] = dict(
            arrays=summ(arr), arrays_long=summ(longa), arrays_short=summ(shorta),
            controls=summ(ctl), array_sites=n_sites, genes=n_genes)
    return res

if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1]), indent=1))
