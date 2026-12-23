#!/usr/bin/env python3
"""c193: loci de ARNt UCA, genes ricos en UGA, GC3 y la prueba de contaminacion.

Criterio en conjeturas/c193/CRITERIO.md (commit bf6caa7, anterior a este codigo).
"""
import os
# Carpeta de trabajo con los datos descargados. Por omisión, la del script.
WORKDIR = os.environ.get('REPL_WORK', os.path.dirname(os.path.abspath(__file__)))

import collections, glob, json, os, re, sys
import pyrodigal

EX = f'{WORKDIR}/c193/ex'
COMP = str.maketrans('ACGTN', 'TGCAN')
rc = lambda s: s.translate(COMP)[::-1]
STOPS = ('TAA', 'TAG', 'TGA')


def load_fna(p):
    seqs, k = {}, None
    for line in open(p):
        if line[0] == '>':
            k = line[1:].split()[0]; seqs[k] = []
        else:
            seqs[k].append(line.strip().upper())
    return {k: ''.join(v) for k, v in seqs.items()}


def load_gff(p):
    """devuelve tRNAs [(contig,start,end,strand,product,anticodon_pos)] y CDS [(contig,s,e,st,product)]"""
    trnas, cds = [], []
    for line in open(p):
        if line[0] == '#':
            continue
        f = line.rstrip('\n').split('\t')
        if len(f) < 9:
            continue
        attr = f[8]
        if f[2] == 'tRNA':
            prod = re.search(r'product=([^;]*)', attr)
            ac = re.search(r'anticodon=\(pos:(?:complement\()?(\d+)\.\.(\d+)', attr)
            trnas.append((f[0], int(f[3]), int(f[4]), f[6],
                          prod.group(1) if prod else '', 
                          (int(ac.group(1)), int(ac.group(2))) if ac else None))
        elif f[2] == 'CDS':
            prod = re.search(r'product=([^;]*)', attr)
            cds.append((f[0], int(f[3]), int(f[4]), f[6], prod.group(1) if prod else ''))
    return trnas, cds


def uga_rich_frames(seq, ordinary):
    """marcos de >=150 codones, <=20% de solape con marcos ordinarios, >=5 UGA y >=1.5/100 codones"""
    out = []
    n = len(seq)
    occ = [0] * (n + 1)
    for a, b in ordinary:
        for i in range(max(0, a), min(n, b)):
            occ[i] = 1
    for strand, s in (('+', seq), ('-', rc(seq))):
        for f in range(3):
            i = f
            start = None
            cods = []
            while i + 3 <= n:
                c = s[i:i + 3]
                if c in STOPS and c != 'TGA':
                    if start is not None and len(cods) >= 150:
                        out.append((strand, start, i, cods))
                    start, cods = None, []
                else:
                    if start is None:
                        start = i
                    cods.append(c)
                i += 3
            if start is not None and len(cods) >= 150:
                out.append((strand, start, i, cods))
    res = []
    for strand, a, b, cods in out:
        nuga = sum(1 for c in cods if c == 'TGA')
        if nuga < 5 or nuga / len(cods) * 100 < 1.5:
            continue
        if strand == '+':
            ga, gb = a, b
        else:
            ga, gb = n - b, n - a
        ov = sum(occ[ga:gb]) / max(1, gb - ga)
        if ov > 0.20:
            continue
        gc3 = sum(1 for c in cods if c[2] in 'GC') / len(cods)
        res.append({'strand': strand, 'start': ga, 'end': gb, 'ncod': len(cods),
                    'nuga': nuga, 'uga_per100': 100 * nuga / len(cods), 'gc3': gc3,
                    'overlap': ov})
    return res


def main():
    report = {}
    for fna in sorted(glob.glob(f'{EX}/*.fna')):
        acc = os.path.basename(fna)[:-4]
        seqs = load_fna(fna)
        gff = f'{EX}/{acc}.gff'
        gc = sum(c in 'GC' for s in seqs.values() for c in s) / sum(len(s) for s in seqs.values())
        entry = {'acc': acc, 'contigs': len(seqs), 'bp': sum(len(s) for s in seqs.values()),
                 'gc': round(gc, 3), 'annotated': os.path.exists(gff), 'loci': []}

        # genes ordinarios: anotados si hay GFF, si no con pyrodigal
        orf = pyrodigal.GeneFinder()
        big = [v for v in seqs.values() if len(v) > 20000] or list(seqs.values())
        orf.train(*big)
        pred = {c: orf.find_genes(s) for c, s in seqs.items()}
        ord_by_c = {c: [(g.begin - 1, g.end) for g in gl] for c, gl in pred.items()}
        # fraccion de genes ordinarios que terminan en UGA, en todo el genoma
        ends = collections.Counter()
        for c, gl in pred.items():
            for g in gl:
                s = seqs[c]
                stop = s[g.end - 3:g.end] if g.strand == 1 else rc(s[g.begin - 1:g.begin + 2])
                ends[stop] += 1
        tot = sum(ends[x] for x in STOPS)
        entry['stop_usage_genome'] = {x: round(ends[x] / tot, 3) for x in STOPS}
        entry['n_genes'] = sum(len(v) for v in pred.values())

        # marcos ricos en UGA por contig
        rich = {}
        for c, s in seqs.items():
            r = uga_rich_frames(s, ord_by_c[c])
            if r:
                rich[c] = r
        entry['n_uga_rich'] = sum(len(v) for v in rich.values())
        entry['uga_rich'] = {c: v for c, v in rich.items()}

        if entry['annotated']:
            trnas, cds = load_gff(gff)
            for (c, a, b, st, prod, ac) in trnas:
                if ac is None:
                    continue
                s = seqs[c]
                tri = s[ac[0] - 1:ac[1]]
                if st == '-':
                    tri = rc(tri)
                if tri != 'TCA':
                    continue
                L = {'contig': c, 'start': a, 'end': b, 'strand': st,
                     'product': prod, 'anticodon': tri}
                # RNasa III a <=1.5 kb
                L['rnaseIII'] = [(cs, ce, p) for (cc, cs, ce, cst, p) in cds
                                 if cc == c and re.search('ribonuclease III', p, re.I)
                                 and min(abs(cs - b), abs(a - ce)) <= 1500]
                # segundo ARNt UCG/CCG a <=6 kb
                sec = []
                for (c2, a2, b2, st2, p2, ac2) in trnas:
                    if c2 != c or ac2 is None or (a2, b2) == (a, b):
                        continue
                    t2 = s[ac2[0] - 1:ac2[1]]
                    if st2 == '-':
                        t2 = rc(t2)
                    if t2 in ('TCG', 'CCG') and min(abs(a2 - b), abs(a - b2)) <= 6000:
                        sec.append((t2, p2, a2))
                L['segundo_arnt'] = sec
                # gen rico en UGA a <=6 kb
                L['rico_cerca'] = [r for r in rich.get(c, [])
                                   if min(abs(r['start'] - b), abs(a - r['end'])) <= 6000
                                   or (r['start'] <= a and b <= r['end'])]
                # genes ordinarios a <=10 kb y su codon de paro
                e2 = collections.Counter()
                for g in pred[c]:
                    if min(abs(g.begin - b), abs(a - g.end)) > 10000 and not (g.begin <= a and b <= g.end):
                        continue
                    stop = s[g.end - 3:g.end] if g.strand == 1 else rc(s[g.begin - 1:g.begin + 2])
                    e2[stop] += 1
                t2n = sum(e2[x] for x in STOPS)
                L['paro_10kb'] = {x: e2[x] for x in STOPS}
                L['frac_UGA_10kb'] = round(e2['TGA'] / t2n, 3) if t2n else None
                L['n_genes_10kb'] = t2n
                # GC3 de los genes vecinos ordinarios (control)
                g3 = []
                for g in pred[c]:
                    if min(abs(g.begin - b), abs(a - g.end)) > 10000:
                        continue
                    seqg = g.sequence()
                    cods = [seqg[i:i+3] for i in range(0, len(seqg) - 2, 3)]
                    if len(cods) >= 50:
                        g3.append(sum(1 for x in cods if x[2] in 'GC') / len(cods))
                L['gc3_vecinos'] = sorted(g3)[len(g3)//2] if g3 else None
                entry['loci'].append(L)
        report[acc] = entry
    json.dump(report, open(f'{WORKDIR}/c193/reporte.json', 'w'), indent=1)

    print(f'{"ensamblado":18s} {"GC":>5s} {"genes":>6s} {"UGA-paro":>9s} {"ricos":>6s} {"loci UCA":>9s}')
    for acc, e in report.items():
        print(f'{acc:18s} {e["gc"]:>5.3f} {e["n_genes"]:>6d} '
              f'{e["stop_usage_genome"]["TGA"]:>9.3f} {e["n_uga_rich"]:>6d} '
              f'{len(e["loci"]) if e["annotated"] else "-":>9}')


if __name__ == '__main__':
    main()
