#!/usr/bin/env python3
"""
DUAL-009 involution check (Cosmo, 2026-12-02; rebuilt for the repo record —
the original ran from the workspace path cited in INVOLUTION.md).

Verifies, in exact arithmetic:
  1. h(v) = (v0, v6, v5, v4, v3, v2, v1, v7) is an involution preserving
     the 240 E8 roots, with h g h^-1 = g^-1 on every root
     (g = the coordinate 7-cycle of DUAL-006).
  2. The induced affine action of h on the 2^18 antipodal-transversal
     masks has ZERO fixed points (affine system over GF(2)^18
     inconsistent; also brute-forced over all 262,144 masks).
  3. Class swap on the pilot: for all 256 pilot masks, the (k, f, q)
     of h(m), each computed from scratch, equals the component swap
     (trivial, U*, U) of the (k, f, q) of m.

Conventions (roots, orbit pairs, kernel, F_ind, isotypic dims) follow
repro_dual.py in this directory.
"""
from collections import Counter

# ---------- E8 roots, doubled coordinates (as repro_dual.py) ----------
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
assert len(R) == 240
Rset = set(R)

def neg(v): return tuple(-x for x in v)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def g(v): return (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
def h(v): return (v[0], v[6], v[5], v[4], v[3], v[2], v[1], v[7])
def ginv(v):
    w = v
    for _ in range(6): w = g(w)
    return w

# ---------- check 1: h in W(E8), h g h^-1 = g^-1 ----------
assert all(h(h(v)) == v for v in R), "h not an involution"
assert all(h(v) in Rset for v in R), "h does not preserve the roots"
assert all(h(g(h(v))) == ginv(v) for v in R), "h g h^-1 != g^-1"
print("check 1 PASS: h involution, preserves 240 roots, h g h^-1 = g^-1 on all roots")

# ---------- antipodal orbit pairs under g (as repro_dual.py) ----------
seen = set(); O = []
for v in R:
    if v in seen: continue
    orb = []; u = v
    while True:
        orb.append(u); seen.add(u); seen.add(neg(u)); u = g(u)
        if u == v: break
    O.append(orb)
assert len(O) == 18
pair_of = {}
for i, o in enumerate(O):
    for v in o: pair_of[v] = (i, 0)
    for v in o: pair_of[neg(v)] = (i, 1)

# induced affine action: h(m)_{sigma(i)} = m_i XOR flip_i
sigma = [None] * 18; flip = [0] * 18
for i, o in enumerate(O):
    j, s = pair_of[h(o[0])]
    sigma[i] = j; flip[i] = s
    for v in o:  # consistent across the whole orbit pair
        jj, ss = pair_of[h(v)]
        assert jj == j and ss == s
print("pair map sigma:", sigma)
print("flips on pairs:", [i for i in range(18) if flip[i]])

def h_mask(m):
    out = 0
    for i in range(18):
        bit = ((m >> i) & 1) ^ flip[i]
        out |= bit << sigma[i]
    return out

# ---------- check 2: zero fixed masks ----------
# affine system: for each i, m_{sigma(i)} + m_i = flip_i  ->  inconsistent?
rows = []
for i in range(18):
    row = (1 << sigma[i]) ^ (1 << i)  # XOR: self-mapped pairs cancel to 0
    rows.append((row, flip[i]))
# row-reduce the augmented system over GF(2)
piv = {}
inconsistent = False
for row, rhs in rows:
    x, b = row, rhs
    while x:
        hb = x.bit_length()
        if hb not in piv: piv[hb] = (x, b); break
        x ^= piv[hb][0]; b ^= piv[hb][1]
    else:
        if b: inconsistent = True
assert inconsistent, "affine system consistent -- fixed masks would exist"
fixed_brute = sum(1 for m in range(262144) if h_mask(m) == m)
assert fixed_brute == 0
print("check 2 PASS: affine fixed-point system inconsistent; brute force over 262,144 masks: 0 fixed")

# ---------- class machinery (as repro_dual.py) ----------
def rank_of(vecs):
    piv = {}
    for x in vecs:
        while x:
            hb = x.bit_length()
            if hb not in piv: piv[hb] = x; break
            x ^= piv[hb]
    return len(piv)

def in_span(basis_piv, x):
    while x:
        hb = x.bit_length()
        if hb not in basis_piv: return False
        x ^= basis_piv[hb]
    return True

def pivot_map(vecs):
    piv = {}
    for x in vecs:
        while x:
            hb = x.bit_length()
            if hb not in piv: piv[hb] = x; break
            x ^= piv[hb]
    return piv

def kernel_basis(B):
    rows = B[:]; piv_cols = []; r = 0
    for c in range(120):
        p = next((i for i in range(r, 120) if (rows[i] >> c) & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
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
    ix = {v: i for i, v in enumerate(P)}
    perm = [ix[g(v)] for v in P]
    B = []
    for a in P:
        row = 0
        for j, b in enumerate(P):
            if dot(a, b) == -4: row |= 1 << j
        B.append(row)
    K = kernel_basis(B)
    def act(x):
        y = 0
        for i in range(120):
            if (x >> i) & 1: y |= 1 << perm[i]
        return y
    funcs = []
    for a in R:
        v = 0
        for j, b in enumerate(P):
            if abs(dot(a, b)) == 4: v |= 1 << j
        funcs.append(v)
    Fker = [v for v in funcs if all(not par(row & v) for row in B)]
    Fp = pivot_map(Fker)
    F = list(Fp.values())
    def dims(S):
        if not S: return [0, 0, 0]
        d1 = len(S) - rank_of([act(x) ^ x for x in S])
        d2 = len(S) - rank_of([act(act(act(x))) ^ act(x) ^ x for x in S])
        d3 = len(S) - rank_of([act(act(act(x))) ^ act(act(x)) ^ x for x in S])
        return [d1, d2, d3]
    k = dims(K); f = dims(F); q = [a - b for a, b in zip(k, f)]
    return k, f, q

# ---------- check 3: pilot class swap ----------
def swap(t): return [t[0], t[2], t[1]]
bad = []
for m in range(256):
    k, f, q = run_mask(m)
    k2, f2, q2 = run_mask(h_mask(m))
    if not (k2 == swap(k) and f2 == swap(f) and q2 == swap(q)):
        bad.append(m)
assert not bad, f"swap failed on masks {bad}"
print("check 3 PASS: (k, f, q) of h(m) = component swap of (k, f, q) of m, all 256 pilot masks")
print("ALL CHECKS PASS")
