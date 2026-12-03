#!/usr/bin/env python3
"""F_ind vs F_int over the whole population, via the 64-cell structure (cells.py).
F_ind (filed, DUAL-007): span of individual root parity functionals lying in K.
F_int (alternative):     (span of ALL root parity functionals) intersect K.
For each of the 64 cells, up to 40 random masks are evaluated under both definitions; the pair of
labels is asserted constant within each cell and then weighted by the cell size (4096).
Sampled-verified extrapolation, not an exhaustive F_int census. Run from this directory:
    python3 falt_cells.py
"""
import random
from collections import Counter, defaultdict
from eval_audit import Eval
from cells import sign_form_rows, T_of

_, rowints = sign_form_rows()
E = Eval("coord")
random.seed(5)
cells = defaultdict(list)
for _ in range(6000):
    m = random.getrandbits(18)
    cells[T_of(m, rowints)].append(m)
print("cells hit:", len(cells), "(expect 64)")
bad = 0; rep = {}
for t, ms in cells.items():
    labs = {E.label(m, alt=True) for m in ms[:40]}
    if len(labs) != 1: bad += 1
    rep[t] = next(iter(labs))
print("cells where (F_ind label, F_int label) is NOT constant:", bad)
cnt = Counter()
for a_b in rep.values(): cnt[a_b] += 4096
print("population split, F_ind class -> F_int class (masks):")
for (a, b), n in sorted(cnt.items(), key=lambda x: -x[1]): print(f"  {a:26s} -> {b:26s} {n}")
same = sum(n for (a, b), n in cnt.items() if a == b)
print("masks whose class is unchanged:", same, "of", 1 << 18)
altq = Counter()
for (a, b), n in cnt.items(): altq[b] += n
print("population histogram under F_int:")
for k, v in sorted(altq.items()): print(f"  {k:28s} {v}")
