#!/usr/bin/env python3
"""Conjecture 176: do two identical 10-bp boxes precede archaeal Fic genes that carry the
DUF6788 beta-sheet domain more often than Fic genes without it, or random genes?

For every archaeal genome: predict genes (Prodigal), find Fic (PF02661) and DUF6788
(PF20586) by pyhmmer at each profile's gathering threshold, then look in the upstream
window of each gene for a 10-mer that occurs twice without overlapping.

One JSON line per genome; resumable.
"""
import sys, os, json, zipfile, io, random, subprocess
import pyrodigal, pyhmmer

API = ('https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/{acc}/download'
       '?include_annotation_type=GENOME_FASTA&filename=g.zip')
FIC, DOMAIN = 'PF02661', 'phmmer'
# The amendment detects the beta-sheet domain by sequence search with the catalogue's own
# representative (A0A849QMJ7, recovered from UniParc as UPI0019F53AFF) instead of a profile.
DOMAIN_QUERY = os.environ.get('DOMAIN_QUERY', '')
DOMAIN_EVALUE = 1e-5
WINDOWS = (100, 200, 300)
BOX = 10


def parse_fasta(fh):
    name, buf = None, []
    for line in fh:
        if line.startswith('>'):
            if name: yield name, ''.join(buf)
            name, buf = line[1:].split()[0], []
        else: buf.append(line.strip())
    if name: yield name, ''.join(buf)


def paired_box(seq, k=BOX):
    """True if some k-mer occurs at least twice in seq without the two copies overlapping."""
    seen = {}
    for i in range(len(seq) - k + 1):
        kmer = seq[i:i+k]
        if 'N' in kmer: continue
        j = seen.get(kmer)
        if j is None:
            seen[kmer] = i
        elif i - j >= k:
            return True
    return False


def upstream(contig, gene, win):
    """Upstream window of a gene, on the gene's own strand."""
    if gene.strand == 1:
        lo = gene.begin - 1 - win
        if lo < 0: return None
        return contig[lo:gene.begin-1]
    hi = gene.end + win
    if hi > len(contig): return None
    s = contig[gene.end:hi]
    return s.translate(str.maketrans('ACGT', 'TGCA'))[::-1]


def load_hmms(d):
    out = {}
    with pyhmmer.plan7.HMMFile(os.path.join(d, FIC + '.hmm')) as fh:
        out[FIC] = next(fh)
    return out


def domain_query():
    """The 57-residue representative, as a digitized query for phmmer."""
    seq = ''.join(l.strip() for l in open(DOMAIN_QUERY) if not l.startswith('>'))
    return pyhmmer.easel.TextSequence(name=b'A0A849QMJ7', sequence=seq.upper()).digitize(
        pyhmmer.easel.Alphabet.amino())


def analyse(acc, hmms, outdir, seed=0):
    rng = random.Random(seed)
    p = os.path.join(outdir, f'{acc}.zip')
    subprocess.run(['curl', '-sS', '-m', '300', '-L', '-o', p, API.format(acc=acc)],
                   check=True)
    try:
        z = zipfile.ZipFile(p)
        fna = [x for x in z.namelist() if x.endswith('.fna')]
        if not fna: return dict(accession=acc, error='no fasta')
        with z.open(fna[0]) as fh:
            contigs = [(a, b.upper()) for a, b in parse_fasta(io.TextIOWrapper(fh))]
    finally:
        if os.path.exists(p): os.remove(p)
    if not contigs: return dict(accession=acc, error='empty')

    gf = pyrodigal.GeneFinder(meta=True)
    genes = []          # (contig sequence, gene, protein id)
    alpha = pyhmmer.easel.Alphabet.amino()
    seqs = []
    for name, s in contigs:
        for i, g in enumerate(gf.find_genes(s), 1):
            pid = f'{name}_{i}'
            genes.append((s, g, pid))
            aa = g.translate().rstrip('*').replace('*', 'X')
            if len(aa) >= 30:
                seqs.append(pyhmmer.easel.TextSequence(name=pid.encode(),
                                                       sequence=aa).digitize(alpha))
    found = {FIC: set(), DOMAIN: set()}
    byname = {}
    for pf, hmm in hmms.items():
        nm = hmm.accession or hmm.name
        byname[(nm.decode() if isinstance(nm, bytes) else str(nm)).split('.')[0]] = pf
    for top in pyhmmer.hmmsearch(list(hmms.values()), seqs, bit_cutoffs='gathering'):
        q = top.query.accession or top.query.name
        q = (q.decode() if isinstance(q, bytes) else str(q)).split('.')[0]
        pf = byname.get(q)
        if not pf: continue
        for h in top:
            if h.included:
                nm = h.name
                found[pf].add(nm.decode() if isinstance(nm, bytes) else str(nm))
    # the amended domain detector: phmmer with the published representative
    for top in pyhmmer.phmmer([domain_query()], seqs):
        for h in top:
            if h.evalue <= DOMAIN_EVALUE:
                nm = h.name
                found[DOMAIN].add(nm.decode() if isinstance(nm, bytes) else str(nm))

    fic_with = [g for g in genes if g[2] in found[FIC] and g[2] in found[DOMAIN]]
    fic_without = [g for g in genes if g[2] in found[FIC] and g[2] not in found[DOMAIN]]
    n_rand = max(len(fic_with) + len(fic_without), 10)
    rand = rng.sample(genes, min(n_rand, len(genes)))

    out = dict(accession=acc, genes=len(genes),
               fic_with=len(fic_with), fic_without=len(fic_without), random_n=len(rand))
    for win in WINDOWS:
        for label, group in (('with', fic_with), ('without', fic_without), ('rand', rand)):
            hits = tot = 0
            for s, g, _ in group:
                u = upstream(s, g, win)
                if u is None or len(u) < win: continue
                tot += 1
                if paired_box(u): hits += 1
            out[f'{label}_{win}'] = [hits, tot]
    return out


def main():
    acc_file, hmm_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    accs = [l.strip().split('\t')[0] for l in open(acc_file) if l.strip()]
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            try: done.add(json.loads(line)['accession'])
            except Exception: pass
    tmp = os.path.join(os.path.dirname(out_path) or '.', 'dl176')
    os.makedirs(tmp, exist_ok=True)
    hmms = load_hmms(hmm_dir)
    with open(out_path, 'a') as out:
        for i, acc in enumerate(accs, 1):
            if acc in done: continue
            try:
                r = analyse(acc, hmms, tmp)
            except Exception as e:
                r = dict(accession=acc, error=repr(e)[:200])
            out.write(json.dumps(r) + '\n'); out.flush()
            if i % 25 == 0 or r.get('fic_with'):
                print(f"{i}/{len(accs)} {acc} fic+dom={r.get('fic_with','-')} "
                      f"fic={r.get('fic_without','-')}", flush=True)


if __name__ == '__main__':
    main()
