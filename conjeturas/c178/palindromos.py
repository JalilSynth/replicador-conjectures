#!/usr/bin/env python3
"""Conjecture 178, spot-check of its named example: does the RhuM gene on contig
CAXXKE010000005.1 of GCA_963674845.2 carry a perfect 27-bp palindrome at codons 83-92?
Assumption-light: find every perfect palindrome >= 26 bp in the assembly (arms that are
exact reverse complements, with 0 or 1 unpaired centre base), then see where they sit
relative to Prodigal genes."""
import sys, zipfile, io, json
import pyrodigal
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

def rc(s): return s.translate(COMP)[::-1]

def palindromes(s, min_len=26):
    """maximal perfect palindromes (arm length >= min_len//2) with a 0- or 1-bp centre"""
    out = []
    n = len(s)
    for spacer in (0, 1):
        for c in range(n):
            a = c; b = c + spacer
            if b >= n: break
            k = 0
            while a-k-1 >= 0 and b+k+1 < n and s[a-k-1] == rc(s[b+k+1]):
                k += 1
            if (b+k+1)-(a-k) >= min_len:
                out.append((a-k, b+k+1, (b+k+1)-(a-k)))
    # keep maximal, non-duplicated
    out.sort(key=lambda x: (-x[2], x[0]))
    kept = []
    for st, en, L in out:
        if not any(st >= s2 and en <= e2 for s2, e2, _ in kept): kept.append((st, en, L))
    return kept

def run(path, focus_contig=None):
    contigs = load(path)
    gf = pyrodigal.GeneFinder(meta=False)
    gf.train(*[s for _, s in contigs])
    res = []
    for name, s in contigs:
        if focus_contig and not name.startswith(focus_contig): continue
        genes = list(gf.find_genes(s))
        for st, en, L in palindromes(s):
            hit = None
            for i, g in enumerate(genes, 1):
                if g.begin-1 <= st and en <= g.end:
                    if g.strand == 1: codon = (st - (g.begin-1))//3 + 1
                    else: codon = (g.end - en)//3 + 1
                    hit = dict(gene=f'{name}_{i}', strand=g.strand,
                               aa_len=(g.end-g.begin+1)//3, codon_start=codon)
            res.append(dict(contig=name, start=st+1, end=en, length=L,
                            seq=s[st:en], in_gene=hit))
    res.sort(key=lambda r: -r['length'])
    return dict(contigs=len(contigs), palindromes=len(res), top=res[:12])

if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None), indent=1))
