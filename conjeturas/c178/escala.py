#!/usr/bin/env python3
"""Conjecture 178 at scale: how often does a perfect palindrome sit inside a RhuM gene,
and does shuffling synonymous codons destroy it?

Sample: NCBI Datasets reference genomes of bacteria and archaea
  (filters.reference_only=true), sorted by accession, every Nth taken to reach the cap.
Domain: Pfam PF13310 (Virulence_RhuM) with the profile's own gathering threshold.
Palindrome: arms of >= 13 bp that are exact reverse complements, 0 or 1 unpaired centre.
Controls: (a) 20 synonymous-codon shuffles per RhuM gene, protein and codon usage intact;
          (b) every other predicted CDS in the same genomes.
Writes one JSON line per genome, so a run can be stopped and resumed.
"""
import sys, os, json, zipfile, io, random, subprocess, collections
import pyrodigal, pyhmmer

COMP = str.maketrans('ACGT', 'TGCA')
MIN_ARM = 13
API = ('https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/{acc}/download'
       '?include_annotation_type=GENOME_FASTA&filename=g.zip')

CODONS = collections.defaultdict(list)
TABLE = pyhmmer.easel.GeneticCode(11)


def parse_fasta(fh):
    name, buf = None, []
    for line in fh:
        if line.startswith('>'):
            if name: yield name, ''.join(buf)
            name, buf = line[1:].split()[0], []
        else: buf.append(line.strip())
    if name: yield name, ''.join(buf)


def rc(s): return s.translate(COMP)[::-1]


def has_palindrome(s, min_arm=MIN_ARM):
    """True if s contains a perfect palindrome with arms >= min_arm (0 or 1 centre base).

    Pure slicing: rc(s[a:b]) == rcs[n-b:n-a] with rcs computed once, which is what makes
    this fast enough to scan every CDS of hundreds of genomes.
    """
    n, m = len(s), min_arm
    rcs = s.translate(COMP)[::-1]
    for spacer in (0, 1):
        for i in range(0, n - 2*m - spacer + 1):
            j = i + m + spacer
            if s[i:i+m] == rcs[n-j-m:n-j]:
                return True
    return False


def translate(nt):
    from pyhmmer.easel import TextSequence
    return str(TextSequence(sequence=nt).digitize(pyhmmer.easel.Alphabet.dna())
               .translate(TABLE).textize().sequence)


def shuffle_synonymous(cds, rng):
    """Permute codons within each amino-acid class: protein and codon counts unchanged."""
    codons = [cds[i:i+3] for i in range(0, len(cds) - len(cds) % 3, 3)]
    aa = [translate(c) if len(c) == 3 else 'X' for c in codons]
    byaa = collections.defaultdict(list)
    for i, a in enumerate(aa): byaa[a].append(i)
    out = list(codons)
    for a, idxs in byaa.items():
        pool = [codons[i] for i in idxs]
        rng.shuffle(pool)
        for i, c in zip(idxs, pool): out[i] = c
    return ''.join(out) + cds[len(codons)*3:]


def load_hmm(path):
    with pyhmmer.plan7.HMMFile(path) as fh:
        return next(fh)


def genome_zip(acc, outdir):
    p = os.path.join(outdir, f'{acc}.zip')
    subprocess.run(['curl', '-sS', '-m', '300', '-L', '-o', p, API.format(acc=acc)],
                   check=True)
    return p


def analyse(acc, hmm, outdir, shuffles=20, seed=0):
    rng = random.Random(seed)
    zp = genome_zip(acc, outdir)
    try:
        z = zipfile.ZipFile(zp)
        fna = [x for x in z.namelist() if x.endswith('.fna')]
        if not fna: return dict(accession=acc, error='no fasta')
        with z.open(fna[0]) as fh:
            contigs = [(a, b.upper()) for a, b in parse_fasta(io.TextIOWrapper(fh))]
    finally:
        if os.path.exists(zp): os.remove(zp)
    if not contigs: return dict(accession=acc, error='empty')

    gf = pyrodigal.GeneFinder(meta=False)
    try:
        gf.train(*[s for _, s in contigs])
    except Exception:
        gf = pyrodigal.GeneFinder(meta=True)

    cds, prots = [], []
    for name, s in contigs:
        for i, g in enumerate(gf.find_genes(s), 1):
            cds.append(g.sequence())
            prots.append(f'{name}_{i}')

    # RhuM domain search
    alpha = pyhmmer.easel.Alphabet.amino()
    seqs = []
    for n, c in zip(prots, cds):
        aa = translate(c).rstrip('*').replace('*', 'X')
        if len(aa) >= 20:
            seqs.append(pyhmmer.easel.TextSequence(name=n.encode(), sequence=aa)
                        .digitize(alpha))
    hits = set()
    for top in pyhmmer.hmmsearch([hmm], seqs, bit_cutoffs='gathering'):
        for h in top:
            if h.included:
                nm = h.name
                hits.add(nm.decode() if isinstance(nm, bytes) else str(nm))

    idx = {n: c for n, c in zip(prots, cds)}
    rhum = [idx[n] for n in hits if n in idx]
    rhum_pal = sum(1 for c in rhum if has_palindrome(c))
    sh_pal = sh_tot = 0
    for c in rhum:
        for _ in range(shuffles):
            sh_tot += 1
            if has_palindrome(shuffle_synonymous(c, rng)): sh_pal += 1
    others = [c for n, c in zip(prots, cds) if n not in hits]
    other_pal = sum(1 for c in others if has_palindrome(c))
    return dict(accession=acc, contigs=len(contigs), genes=len(cds),
                rhum_genes=len(rhum), rhum_with_palindrome=rhum_pal,
                shuffled_total=sh_tot, shuffled_with_palindrome=sh_pal,
                other_genes=len(others), other_with_palindrome=other_pal)


def main():
    acc_file, hmm_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    accs = sorted(set(l.strip() for l in open(acc_file) if l.strip()))
    step = max(1, len(accs) // cap)
    sample = accs[::step][:cap]
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            try: done.add(json.loads(line)['accession'])
            except Exception: pass
    tmp = os.path.join(os.path.dirname(out_path) or '.', 'dl')
    os.makedirs(tmp, exist_ok=True)
    hmm = load_hmm(hmm_path)
    with open(out_path, 'a') as out:
        for i, acc in enumerate(sample, 1):
            if acc in done: continue
            try:
                r = analyse(acc, hmm, tmp)
            except Exception as e:
                r = dict(accession=acc, error=repr(e)[:200])
            out.write(json.dumps(r) + '\n'); out.flush()
            print(f'{i}/{len(sample)} {acc} {r.get("rhum_genes", "-")}', flush=True)


if __name__ == '__main__':
    main()
