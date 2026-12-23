#!/usr/bin/env python3
"""Save the nucleotide CDS of every RhuM-domain gene found in the sampled genomes, so the
palindrome definition can be varied afterwards without downloading the genomes again.

Reuses the sampling, gene prediction and domain search of escala.py: the only thing it
changes is that it writes sequences instead of counts.
"""
import sys, os, json, zipfile, io
import pyrodigal, pyhmmer
import escala


def rhum_cds(acc, hmm, outdir):
    zp = escala.genome_zip(acc, outdir)
    try:
        z = zipfile.ZipFile(zp)
        fna = [x for x in z.namelist() if x.endswith('.fna')]
        if not fna: return []
        with z.open(fna[0]) as fh:
            contigs = [(a, b.upper()) for a, b in escala.parse_fasta(io.TextIOWrapper(fh))]
    finally:
        if os.path.exists(zp): os.remove(zp)

    gf = pyrodigal.GeneFinder(meta=False)
    try:
        gf.train(*[s for _, s in contigs])
    except Exception:
        gf = pyrodigal.GeneFinder(meta=True)

    names, cds = [], []
    for name, s in contigs:
        for i, g in enumerate(gf.find_genes(s), 1):
            names.append(f'{name}_{i}'); cds.append(g.sequence())

    alpha = pyhmmer.easel.Alphabet.amino()
    seqs = []
    for n, c in zip(names, cds):
        aa = escala.translate(c).rstrip('*').replace('*', 'X')
        if len(aa) >= 20:
            seqs.append(pyhmmer.easel.TextSequence(name=n.encode(), sequence=aa)
                        .digitize(alpha))
    hits = set()
    for top in pyhmmer.hmmsearch([hmm], seqs, bit_cutoffs='gathering'):
        for h in top:
            if h.included:
                nm = h.name
                hits.add(nm.decode() if isinstance(nm, bytes) else str(nm))
    return [(n, c) for n, c in zip(names, cds) if n in hits]


def main():
    jsonl, hmm_path, out_fasta = sys.argv[1], sys.argv[2], sys.argv[3]
    accs = [json.loads(l)['accession'] for l in open(jsonl)
            if json.loads(l).get('rhum_genes', 0) > 0]
    hmm = escala.load_hmm(hmm_path)
    tmp = 'dl'; os.makedirs(tmp, exist_ok=True)
    n = 0
    with open(out_fasta, 'w') as out:
        for i, acc in enumerate(accs, 1):
            try:
                for name, c in rhum_cds(acc, hmm, tmp):
                    out.write(f'>{acc}|{name}\n{c}\n'); n += 1
            except Exception as e:
                print(f'{acc} error {e!r}'[:120], flush=True)
            print(f'{i}/{len(accs)} {acc} total={n}', flush=True)


if __name__ == '__main__':
    main()
