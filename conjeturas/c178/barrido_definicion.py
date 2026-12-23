#!/usr/bin/env python3
"""SECONDARY analysis of conjecture 178, declared as secondary: how much does the
palindrome frequency in RhuM genes depend on how strictly "perfect palindrome" is defined?

The pre-registered primary analysis used arms of 13 bp with zero mismatches. If the
published 82% rests on a looser definition, relaxing it should recover that figure; if
nothing recovers it, the frequency itself is in doubt. Either way the synonymous-codon
shuffle is recomputed at every setting, because a definition loose enough to match shuffled
sequences just as often has stopped measuring anything.

Input: the RhuM CDS FASTA written by dump_rhum.py.
"""
import sys, random, collections, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import escala

COMP = str.maketrans('ACGT', 'TGCA')


def best_palindrome(s, min_arm, max_mismatch):
    """True if s holds a palindrome with arms >= min_arm and at most max_mismatch
    mismatched pairs between the arms (0 or 1 unpaired centre base)."""
    n, m = len(s), min_arm
    rcs = s.translate(COMP)[::-1]
    for spacer in (0, 1):
        for i in range(0, n - 2*m - spacer + 1):
            j = i + m + spacer
            a, b = s[i:i+m], rcs[n-j-m:n-j]
            mm = 0
            for x, y in zip(a, b):
                if x != y:
                    mm += 1
                    if mm > max_mismatch: break
            else:
                return True
    return False


def main():
    fasta = sys.argv[1]
    seqs = []
    with open(fasta) as fh:
        for name, s in escala.parse_fasta(fh):
            seqs.append(s.upper())
    rng = random.Random(0)
    shuffled = [escala.shuffle_synonymous(s, rng) for s in seqs for _ in range(5)]
    rows = []
    for arm in (10, 11, 12, 13):
        for mm in (0, 1, 2):
            real = sum(1 for s in seqs if best_palindrome(s, arm, mm))
            sh = sum(1 for s in shuffled if best_palindrome(s, arm, mm))
            rows.append(dict(arm=arm, mismatches=mm, genes=len(seqs), with_pal=real,
                             pct=round(100*real/len(seqs), 1),
                             shuffled_pct=round(100*sh/len(shuffled), 1)))
            print(f"brazos {arm} pb, desajustes {mm}: "
                  f"{real}/{len(seqs)} genes RhuM ({100*real/len(seqs):.1f}%), "
                  f"barajadas {100*sh/len(shuffled):.1f}%", flush=True)
    json.dump(rows, open('barrido_definicion.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
