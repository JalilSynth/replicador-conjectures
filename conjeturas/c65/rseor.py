#!/usr/bin/env python3
"""Conjecture 65: do RSEoR motifs (RSE[AVILMFWYC]R) recur in large Omnitrophales proteins?
Proteins predicted with pyrodigal (as the catalogue says GTDB uses Prodigal)."""
import sys, zipfile, io, re, json, random
import pyrodigal

MOTIF = re.compile(r'RSE[AVILMFWYC]R')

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

def count_overlapping(seq):
    """exact copies; non-overlapping matches, as 'exact copies' in the paper"""
    return len(MOTIF.findall(seq))

def run(path, shuffles=1000, seed=0):
    contigs = load(path)
    gf = pyrodigal.GeneFinder(meta=False)
    gf.train(*[s for _, s in contigs])
    prots = []
    for name, s in contigs:
        for i, g in enumerate(gf.find_genes(s), 1):
            prots.append((f'{name}_{i}', g.translate().rstrip('*')))
    counts = [(n, len(p), count_overlapping(p)) for n, p in prots]
    counts.sort(key=lambda x: -x[2])
    total = sum(c for _, _, c in counts)
    top9 = counts[:9]
    rest = sum(c for _, _, c in counts[9:])
    longest = max(prots, key=lambda x: len(x[1]))
    # shuffle control on the longest / richest protein
    rng = random.Random(seed)
    target = max(prots, key=lambda x: count_overlapping(x[1]))
    chars = list(target[1])
    sh = []
    for _ in range(shuffles):
        rng.shuffle(chars)
        sh.append(count_overlapping(''.join(chars)))
    return dict(
        proteins=len(prots), motif='RSE[AVILMFWYC]R', total_copies=total,
        longest_protein=dict(id=longest[0], length=len(longest[1]),
                             copies=count_overlapping(longest[1])),
        richest_protein=dict(id=target[0], length=len(target[1]),
                             copies=count_overlapping(target[1])),
        top9=[dict(id=n, length=L, copies=c) for n, L, c in top9],
        copies_in_top9=sum(c for _, _, c in top9), copies_in_rest=rest,
        shuffle_control=dict(n=shuffles, mean=round(sum(sh)/len(sh), 3), max=max(sh)))

if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1]), indent=1))
