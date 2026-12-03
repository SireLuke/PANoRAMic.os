#!/usr/bin/env python3
"""Does the class label depend on the mask only through T(m) (see cells.py)?
Usage: python3 hidden_symmetry.py LABELS.txt
LABELS.txt: one label per line in mask order 0..262143 (e.g. the label stream written by
census-independent.cjs; its SHA-256 is recorded in INDEPENDENT.json).
Result recorded in README.md: rank 6, 64 cells of 4096 masks, label constant on every cell.
Empirical, unproven (DUAL-010 verifies the factorization separately)."""
import sys
from collections import Counter
import numpy as np
from cells import sign_form_rows, nullspace_left

labs = open(sys.argv[1]).read().split("\n")[:-1]
assert len(labs) == 1 << 18
names = sorted(set(labs)); code = {n: i for i, n in enumerate(names)}
L = np.array([code[x] for x in labs], dtype=np.int8)

Mq, rowints = sign_form_rows()
rho, W = nullspace_left(Mq)
print("rank rho of s -> T(s):", rho, "| null space dim 18-rho =", 18 - rho)
M = np.arange(1 << 18)
const = all(bool((L[M ^ int(sum(int(b) << i for i, b in enumerate(w)))] == L).all()) for w in W)
print("label constant on every coset of the null space:", const)
Tm = np.zeros(1 << 18, dtype=np.uint64)
for i in range(18):
    Tm ^= np.where((M >> i) & 1, np.uint64(rowints[i]), np.uint64(0))
uniq, inv = np.unique(Tm, return_inverse=True)
size = (1 << 18) // len(uniq)
print("distinct T values (cells):", len(uniq), "| masks per cell:", size)
first = {}; ok = True
for cell, lab in zip(inv.tolist(), L.tolist()):
    if first.setdefault(cell, lab) != lab: ok = False; break
print("label is a function of T(m):", ok)
if ok:
    for k, v in sorted(Counter(first.values()).items()):
        print(f"  {names[k]:28s} cells {v:3d} -> masks {v * size}")
