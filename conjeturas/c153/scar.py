#!/usr/bin/env python3
"""Re-count the TA-depleted 'scar' of conjecture 153 from a genome FASTA.
Scarred window: observed TA < cutoff * expected TA, expected = nT*nA/(L-1)."""
import sys, gzip, io, zipfile, os, json

def seqs_from_zip(path):
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if n.endswith(('.fna', '.fa', '.fasta')):
            with z.open(n) as fh:
                yield from parse_fasta(io.TextIOWrapper(fh))

def parse_fasta(fh):
    name, buf = None, []
    for line in fh:
        if line.startswith('>'):
            if name: yield name, ''.join(buf)
            name, buf = line[1:].split()[0], []
        else:
            buf.append(line.strip())
    if name: yield name, ''.join(buf)

def scan(path, win=2000, cutoff=0.15, min_acgt=0.9):
    tot = scar = 0
    ratios = []
    bp = 0
    for name, s in seqs_from_zip(path):
        s = s.upper()
        bp += len(s)
        for i in range(0, len(s) - win + 1, win):
            w = s[i:i+win]
            nA, nC, nG, nT = w.count('A'), w.count('C'), w.count('G'), w.count('T')
            if (nA+nC+nG+nT) < min_acgt*win:   # skip N-rich windows
                continue
            exp = nT*nA/(win-1)
            if exp < 5:                        # too few expected to judge
                continue
            obs = w.count('TA')
            r = obs/exp
            ratios.append(r)
            tot += 1
            if r < cutoff: scar += 1
    return dict(file=os.path.basename(path), bp=bp, windows=tot, scarred=scar,
                pct_scarred=round(100*scar/tot, 2) if tot else None,
                median_ratio=round(sorted(ratios)[len(ratios)//2], 3) if ratios else None)

if __name__ == '__main__':
    out = [scan(p, win=int(os.environ.get('WIN', 2000)),
                cutoff=float(os.environ.get('CUTOFF', 0.15))) for p in sys.argv[1:]]
    print(json.dumps(out, indent=1))
