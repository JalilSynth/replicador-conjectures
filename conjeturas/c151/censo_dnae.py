#!/usr/bin/env python3
"""Conjecture 151: is dnaE (family C polymerase) really missing from Woykebacteria and
Katanobacteria, and present in their sister lineages?

For every genome: predict proteins (Prodigal), then search with pyhmmer, at each profile's
own gathering threshold, for
  - PF07733 DNA_pol3_alpha  (dnaE, family C: the normal bacterial replicase)
  - PF00476 DNA_pol_A       (family A polymerase, the proposed substitute)
  - 16 universal ribosomal proteins, used as the completeness proxy that the amendment
    defines, because NCBI reports no CheckM value for these metagenome-assembled genomes.

One JSON line per genome; the run can be stopped and resumed.
"""
import sys, os, json, zipfile, io, subprocess
import pyrodigal, pyhmmer

API = ('https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/{acc}/download'
       '?include_annotation_type=GENOME_FASTA&filename=g.zip')
MARKERS = ['PF00181', 'PF00297', 'PF00573', 'PF00281', 'PF00347', 'PF00298', 'PF00238',
           'PF00252', 'PF00237', 'PF00276', 'PF00189', 'PF00333', 'PF00410', 'PF00411',
           'PF00366', 'PF00203']
DNAE, POLA = 'PF07733', 'PF00476'
TABLE = pyhmmer.easel.GeneticCode(11)


def parse_fasta(fh):
    name, buf = None, []
    for line in fh:
        if line.startswith('>'):
            if name: yield name, ''.join(buf)
            name, buf = line[1:].split()[0], []
        else: buf.append(line.strip())
    if name: yield name, ''.join(buf)


def translate(nt):
    from pyhmmer.easel import TextSequence, Alphabet
    return str(TextSequence(sequence=nt).digitize(Alphabet.dna())
               .translate(TABLE).textize().sequence)


def load_hmms(d):
    out = {}
    for acc in [DNAE, POLA] + MARKERS:
        with pyhmmer.plan7.HMMFile(os.path.join(d, acc + '.hmm')) as fh:
            out[acc] = next(fh)
    return out


def proteins(acc, outdir):
    p = os.path.join(outdir, f'{acc}.zip')
    subprocess.run(['curl', '-sS', '-m', '300', '-L', '-o', p, API.format(acc=acc)],
                   check=True)
    try:
        z = zipfile.ZipFile(p)
        fna = [x for x in z.namelist() if x.endswith('.fna')]
        if not fna: return None
        with z.open(fna[0]) as fh:
            contigs = [(a, b.upper()) for a, b in parse_fasta(io.TextIOWrapper(fh))]
    finally:
        if os.path.exists(p): os.remove(p)
    if not contigs: return None
    gf = pyrodigal.GeneFinder(meta=True)   # MAGs: meta mode is the safe choice
    alpha = pyhmmer.easel.Alphabet.amino()
    seqs = []
    for name, s in contigs:
        for i, g in enumerate(gf.find_genes(s), 1):
            aa = g.translate().rstrip('*').replace('*', 'X')
            if len(aa) >= 30:
                seqs.append(pyhmmer.easel.TextSequence(
                    name=f'{name}_{i}'.encode(), sequence=aa).digitize(alpha))
    return dict(contigs=len(contigs), bp=sum(len(s) for _, s in contigs), seqs=seqs)


def analyse(acc, hmms, outdir):
    d = proteins(acc, outdir)
    if not d: return dict(accession=acc, error='no sequence')
    # one search with every profile at once: much faster than 18 separate searches
    found = {pf: 0 for pf in hmms}
    byname = {}
    for pf, hmm in hmms.items():
        nm = hmm.accession or hmm.name
        byname[(nm.decode() if isinstance(nm, bytes) else str(nm)).split('.')[0]] = pf
    for top in pyhmmer.hmmsearch(list(hmms.values()), d['seqs'], bit_cutoffs='gathering'):
        q = top.query.accession or top.query.name
        q = (q.decode() if isinstance(q, bytes) else str(q)).split('.')[0]
        pf = byname.get(q)
        if pf: found[pf] += sum(1 for h in top if h.included)
    markers = sum(1 for pf in MARKERS if found[pf] > 0)
    return dict(accession=acc, contigs=d['contigs'], bp=d['bp'], proteins=len(d['seqs']),
                dnaE=found[DNAE], polA=found[POLA],
                markers=markers, completeness_proxy=round(markers/len(MARKERS), 3))


def main():
    acc_file, hmm_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    accs = [l.split('\t')[0].strip() for l in open(acc_file) if l.strip()]
    groups = {}
    for l in open(acc_file):
        parts = l.strip().split('\t')
        if parts: groups[parts[0]] = parts[1] if len(parts) > 1 else '?'
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            try: done.add(json.loads(line)['accession'])
            except Exception: pass
    tmp = os.path.join(os.path.dirname(out_path) or '.', 'dl151')
    os.makedirs(tmp, exist_ok=True)
    hmms = load_hmms(hmm_dir)
    with open(out_path, 'a') as out:
        for i, acc in enumerate(accs, 1):
            if acc in done: continue
            try:
                r = analyse(acc, hmms, tmp)
            except Exception as e:
                r = dict(accession=acc, error=repr(e)[:200])
            r['group'] = groups.get(acc, '?')
            out.write(json.dumps(r) + '\n'); out.flush()
            print(f"{i}/{len(accs)} {acc} {r['group']} dnaE={r.get('dnaE','-')} "
                  f"mk={r.get('markers','-')}", flush=True)


if __name__ == '__main__':
    main()
