#!/usr/bin/env python3
"""
Independent reproduction of DUAL-006 / DUAL-007 / DUAL-008(pilot).

Written by Cosmo from the mathematical specification (E8 roots in doubled
coordinates, the coordinate 7-cycle, antipodal transversals, GF(2) cut
matrix, functional span, C7 isotypic decomposition) in Python with a
free-column RREF kernel extraction -- a different language and a different
linear-algebra path from Veldora's JavaScript combo-tracking elimination.
Orbit enumeration order and mask convention follow the filed specification
so masks align 1:1 with experiments/dual_007/RESULTS.json.
"""
import json, sys
from collections import Counter

# ---------- E8 roots, doubled coordinates ----------
R = []
for i in range(8):
    for j in range(i + 1, 8):
        for a in (-2, 2):
            for b in (-2, 2):
                v = [0] * 8; v[i] = a; v[j] = b; R.append(tuple(v))
for k in range(256):
    v = tuple(-1 if (k >> i) & 1 else 1 for i in range(8))
    if sum(1 for x in v if x < 0) % 2 == 0:
        R.append(v)
assert len(R) == 240, len(R)

def neg(v): return tuple(-x for x in v)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def g(v): return (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
assert all(g(g(g(g(g(g(g(v))))))) == v for v in R)          # order divides 7
assert all(g(v) in set(R) for v in R)                        # preserves roots

# ---------- antipodal orbit pairs under g ----------
seen = set(); O = []
Rset = set(R)
for v in R:
    if v in seen: continue
    orb = []; u = v
    while True:
        orb.append(u); seen.add(u); seen.add(neg(u)); u = g(u)
        if u == v: break
    O.append(orb)
print("orbit pairs:", len(O), "| orbit sizes:", Counter(len(o) for o in O))
assert len(O) == 18

# ---------- GF(2) helpers (bitsets as Python ints) ----------
def rank_of(vecs):
    piv = {}
    for x in vecs:
        while x:
            h = x.bit_length()
            if h not in piv: piv[h] = x; break
            x ^= piv[h]
    return len(piv)

def in_span(basis_piv, x):
    while x:
        h = x.bit_length()
        if h not in basis_piv: return False
        x ^= basis_piv[h]
    return True

def pivot_map(vecs):
    piv = {}
    for x in vecs:
        while x:
            h = x.bit_length()
            if h not in piv: piv[h] = x; break
            x ^= piv[h]
    return piv

def kernel_basis(B):
    """Free-column RREF kernel extraction (independent path)."""
    rows = B[:]; piv_cols = []; r = 0
    for c in range(120):
        piv = next((i for i in range(r, 120) if (rows[i] >> c) & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(120):
            if i != r and ((rows[i] >> c) & 1): rows[i] ^= rows[r]
        piv_cols.append(c); r += 1
        if r == 120: break
    free = [c for c in range(120) if c not in set(piv_cols)]
    K = []
    for f in free:
        v = 1 << f
        for i, pc in enumerate(piv_cols):
            if (rows[i] >> f) & 1: v |= 1 << pc
        K.append(v)
    return K

def par(x): return bin(x).count("1") & 1

def run_mask(mask):
    P = []
    for i, o in enumerate(O):
        P.extend(neg(v) for v in o) if (mask >> i) & 1 else P.extend(o)
    assert len(P) == 120 and len(set(P)) == 120
    assert not any(neg(v) in set(P) for v in P)
    ix = {v: i for i, v in enumerate(P)}
    perm = [ix[g(v)] for v in P]
    B = []
    for a in P:
        row = 0
        for j, b in enumerate(P):
            if dot(a, b) == -4: row |= 1 << j
        B.append(row)
    K = kernel_basis(B)
    # kernel sanity: B x = 0 for all basis vectors
    assert all(not par(row & x) for row in B for x in K)
    def act(x):
        y = 0
        for i in range(120):
            if (x >> i) & 1: y |= 1 << perm[i]
        return y
    # invariance of K
    Kp = pivot_map(K)
    assert all(in_span(Kp, act(x)) for x in K)
    # functional span F: parity functionals of ALL roots, filtered to ker B
    funcs = []
    for a in R:
        v = 0
        for j, b in enumerate(P):
            if abs(dot(a, b)) == 4: v |= 1 << j
        funcs.append(v)
    Fker = [v for v in funcs if all(not par(row & v) for row in B)]
    Fp = pivot_map(Fker)
    F = list(Fp.values())
    assert all(in_span(Fp, act(x)) for x in F)   # F g-invariant
    def dims(S):
        if not S: return [0, 0, 0]
        d1 = len(S) - rank_of([act(x) ^ x for x in S])
        d2 = len(S) - rank_of([act(act(act(x))) ^ act(x) ^ x for x in S])
        d3 = len(S) - rank_of([act(act(act(x))) ^ act(act(x)) ^ x for x in S])
        return [d1, d2, d3]
    k = dims(K); f = dims(F); q = [a - b for a, b in zip(k, f)]
    assert sum(k) == len(K) and sum(f) == len(F) and all(x >= 0 for x in q)
    return k, f, q

rows = []
for mask in range(256):
    k, f, q = run_mask(mask)
    rows.append({"mask": mask, "k": k, "f": f, "q": q})
    if mask in (0, 5, 127, 255): print("mask", mask, "k", k, "f", f, "q", q)

# ---------- compare: DUAL-007 RESULTS.json (masks 0..127) ----------
ref = json.load(open("dual007.json_data.json"))["rows"]
mismatch = [r["mask"] for r in ref if rows[r["mask"]]["k"] != r["k"]
            or rows[r["mask"]]["f"] != r["f"] or rows[r["mask"]]["q"] != r["q"]]
print("DUAL-007 comparison: 128 masks,", "ALL MATCH" if not mismatch else f"MISMATCH {mismatch}")

# ---------- compare: DUAL-008 PILOT.json histogram (masks 0..255) ----------
pilot = json.load(open("dual008_data.json"))
hist = Counter("|".join(",".join(map(str, t)) for t in (r["k"], r["f"], r["q"])) for r in rows)
mine = {k: v for k, v in hist.items()}
print("DUAL-008 pilot histogram match:", mine == pilot["hist"])
if mine != pilot["hist"]:
    print("mine:", mine); print("hers:", pilot["hist"])
json.dump(rows, open("repro_rows.json", "w"))
print("saved repro_rows.json")
