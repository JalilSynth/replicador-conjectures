#!/usr/bin/env python3
"""Conjecture 275: among genomes that encode an oxidosqualene/hopene cyclase, is the U32
peptidase family more common in those that lack a squalene epoxidase?

Reuses the genome download, gene prediction and HMM search of the conjecture 151 census;
only the profile set changes. Writes one JSON line per genome and can be resumed.

Profiles: PF13249 / PF13243 (cyclase), PF08491 (squalene epoxidase), PF01136 (peptidase
U32), plus the 16 universal ribosomal markers used as the completeness proxy.
"""
import sys, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'c151'))
import censo_dnae as base

CYCLASE = ['PF13249', 'PF13243']
EPOXIDASE = 'PF08491'
U32 = 'PF01136'


def main():
    acc_file, hmm_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    base.DNAE, base.POLA = EPOXIDASE, U32          # reuse the two single-profile slots
    base.MARKERS = base.MARKERS + CYCLASE          # the rest ride along as "markers"
    accs = [l.strip().split('\t')[0] for l in open(acc_file) if l.strip()]
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            try: done.add(json.loads(line)['accession'])
            except Exception: pass
    tmp = os.path.join(os.path.dirname(out_path) or '.', 'dl275')
    os.makedirs(tmp, exist_ok=True)
    hmms = base.load_hmms(hmm_dir)
    with open(out_path, 'a') as out:
        for i, acc in enumerate(accs, 1):
            if acc in done: continue
            try:
                d = base.proteins(acc, tmp)
                if not d:
                    r = dict(accession=acc, error='no sequence')
                else:
                    found = {pf: 0 for pf in hmms}
                    byname = {}
                    for pf, hmm in hmms.items():
                        nm = hmm.accession or hmm.name
                        key = (nm.decode() if isinstance(nm, bytes) else str(nm)).split('.')[0]
                        byname[key] = pf
                    import pyhmmer
                    for top in pyhmmer.hmmsearch(list(hmms.values()), d['seqs'],
                                                 bit_cutoffs='gathering'):
                        q = top.query.accession or top.query.name
                        q = (q.decode() if isinstance(q, bytes) else str(q)).split('.')[0]
                        pf = byname.get(q)
                        if pf: found[pf] += sum(1 for h in top if h.included)
                    markers = sum(1 for pf in base.MARKERS
                                  if pf not in CYCLASE and found[pf] > 0)
                    r = dict(accession=acc, contigs=d['contigs'], bp=d['bp'],
                             proteins=len(d['seqs']),
                             cyclase=sum(found[p] for p in CYCLASE),
                             epoxidase=found[EPOXIDASE], u32=found[U32],
                             markers=markers, completeness_proxy=round(markers/16, 3))
            except Exception as e:
                r = dict(accession=acc, error=repr(e)[:200])
            out.write(json.dumps(r) + '\n'); out.flush()
            if i % 25 == 0 or r.get('cyclase'):
                print(f"{i}/{len(accs)} {acc} cic={r.get('cyclase','-')} "
                      f"epo={r.get('epoxidase','-')} u32={r.get('u32','-')}", flush=True)


if __name__ == '__main__':
    main()
