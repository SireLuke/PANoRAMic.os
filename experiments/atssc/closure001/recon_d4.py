#!/usr/bin/env python3
"""Independent reconstruction: D4 antipodal transversals, ATSSC-004/005 claims.

Own code; definitions matched to the PRs' files (read, not imported):
- D4 roots: 24 vectors +-e_i +- e_j in Z^4. 12 antipodal pairs, rep = root > -root.
- S: 12 line representatives (2,0,0,0)-type (4) and (1,+-1,+-1,+-1) (8);
  the involutions are the reflections in these 12 lines (F4 long-root lines in
  this normalization; reflections x -> x - (<x,s>/2) s, <s,s>=4).
- A transversal is a 12-bit mask; a group element acts via (pair perm, flip).
Checks: ctrl004 baseline (singles/pairs/triples/quadruples, cover histogram,
orthogonal classes, TD(3,4)); ctrl005 (Latin square isotopy V4 vs C4, triality);
Diablo #272 census (joint stabilizers, orbits, admissible involution class).
"""
import itertools
from collections import Counter
import numpy as np

# ---------- roots, pairs, masks ----------
roots = set()
for i, j in itertools.combinations(range(4), 2):
    for a, b in itertools.product((-1, 1), repeat=2):
        v = [0] * 4; v[i] = a; v[j] = b
        roots.add(tuple(v))
roots = sorted(roots)
assert len(roots) == 24
neg = lambda v: tuple(-x for x in v)
B = [v for v in roots if v > neg(v)]
assert len(B) == 12
idx = {}
for i, r in enumerate(B):
    idx[r] = (i, 0); idx[neg(r)] = (i, 1)

def pair_action(f):
    """f: root->root. Return (sigma, flip): pair i maps to pair sigma[i], rep flips by flip[i]."""
    a = [idx[f(r)] for r in B]
    assert len({j for j, _ in a}) == 12
    return tuple(j for j, _ in a), tuple(b for _, b in a)

def apply_mask(sigma, flip, x):
    y = 0
    for i in range(12):
        y |= (((x >> i) & 1) ^ flip[i]) << sigma[i]
    return y

def fixed_masks(sigma, flip):
    return {x for x in range(4096) if apply_mask(sigma, flip, x) == x}

def equations(sigma, flip):
    """GF(2) rows: bits i, sigma[i]; RHS flip[i]. Row int with bit 12 = RHS."""
    return [((1 << i) ^ (1 << sigma[i])) | (flip[i] << 12) for i in range(12)]

def solve(rows):
    piv = {}
    for a in rows:
        a = int(a)
        while a & 0xFFF:
            k = (a & 0xFFF).bit_length() - 1
            if k not in piv:
                piv[k] = a; break
            a ^= piv[k]
        else:
            if a: return len(piv), False, 0
    return len(piv), True, 1 << (12 - len(piv))

dot = lambda a, b: sum(x * y for x, y in zip(a, b))

# ---------- the 12 reflections ----------
S = [tuple(2 if i == j else 0 for i in range(4)) for j in range(4)] + \
    [(1,) + s for s in itertools.product((-1, 1), repeat=3)]
assert len(S) == 12

def reflect(r, s):
    d = dot(r, s); assert d % 2 == 0
    return tuple(x - (d // 2) * y for x, y in zip(r, s))

acts = [pair_action(lambda r, s=s: reflect(r, s)) for s in S]
E = [equations(*a) for a in acts]
F = [fixed_masks(*a) for a in acts]

print("== ctrl004 baseline ==")
for k in (1, 2, 3, 4):
    hist = Counter(); geo = Counter()
    for I in itertools.combinations(range(12), k):
        rows = [r for i in I for r in E[i]]
        rank, ok, c = solve(rows)
        actual = len(set.intersection(*(F[i] for i in I)))
        assert c == actual, (I, c, actual)
        hist[(rank if ok else None, c)] += 1
        if k == 2:
            geo[(abs(dot(S[I[0]], S[I[1]])), c)] += 1
    print(f" k={k}: {dict(hist)}" + (f"  by |dot|: {dict(geo)}" if k == 2 else ""))
cover = Counter(sum(x in f for f in F) for x in range(4096))
print(" cover histogram (#fixers -> #masks):", dict(cover))

# orthogonal classes: maximal mutually-orthogonal (dot==0) families
classes = []; left = set(range(12))
while left:
    i = min(left)
    C = {j for j in range(12) if j == i or dot(S[i], S[j]) == 0}
    assert len(C) == 4 and all(dot(S[a], S[b]) == 0 for a, b in itertools.combinations(C, 2))
    classes.append(sorted(C)); left -= C
print(" orthogonal classes:", classes)

triples = [I for I in itertools.combinations(range(12), 3)
           if len(set.intersection(*(F[i] for i in I))) == 64]
blocks = [frozenset(set.intersection(*(F[i] for i in t))) for t in triples]
print(f" consistent triples: {len(triples)}; distinct blocks: {len(set(blocks))}; "
      f"each pair in exactly one triple: "
      f"{all(sum(set(p) <= set(t) for t in triples) == 1 for p in itertools.combinations(range(12), 2) if F[p[0]] & F[p[1]])}; "
      f"each line in #triples: {sorted(Counter(i for t in triples for i in t).values())}; "
      f"each triple meets each class once: {all(all(len(set(t) & set(c)) == 1 for c in classes) for t in triples)}")

# ---------- Latin square + isotopy (ctrl005) ----------
C = classes
L = [[next(k for k, c in enumerate(C[2]) if tuple(sorted((a, b, c))) in triples)
      for b in C[1]] for a in C[0]]
assert all(sorted(row) == [0, 1, 2, 3] for row in L)
assert all(sorted(col) == [0, 1, 2, 3] for col in zip(*L))
print(" Latin square (my labeling):", L)
P = list(itertools.permutations(range(4)))
def isotopy_count(op):
    cnt = 0
    for p, q, r in itertools.product(P, repeat=3):
        if all(r[L[i][j]] == op(p[i], q[j]) for i, j in itertools.product(range(4), repeat=2)):
            cnt += 1
    return cnt
print(f" isotopies to C4 table: {isotopy_count(lambda a, b: (a + b) % 4)} (claimed 0)")
print(f" isotopies to V4 table: {isotopy_count(lambda a, b: a ^ b)} (claimed 96)")

# ---------- groups: W(D4), Aut(D4) as root permutations ----------
from fractions import Fraction as Q
def mat_from_perm_cols(cols):  # cols: images of e_i, as tuples of Q
    return tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))
def apply_mat(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) for i in range(4))
def matmul(A, Bm):
    return tuple(tuple(sum(A[i][k] * Bm[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def root_perm(M):
    out = []
    for r in roots:
        v = apply_mat(M, tuple(Q(x) for x in r))
        assert all(x.denominator == 1 for x in v)
        out.append(roots.index(tuple(int(x) for x in v)))
    return tuple(out)

# W(D4): signed permutation matrices, even number of sign changes
Wmats = []
for p in itertools.permutations(range(4)):
    for signs in itertools.product((1, -1), repeat=4):
        if signs.count(-1) % 2 == 0:
            M = [[Q(0)] * 4 for _ in range(4)]
            for i in range(4):
                M[p[i]][i] = Q(signs[i])
            Wmats.append(tuple(tuple(row) for row in M))
assert len(Wmats) == 192
# diagram flip: e4 -> -e4 (odd sign change)
flipM = tuple(tuple(Q(1) if i == j and i < 3 else Q(-1) if i == j else Q(0) for j in range(4)) for i in range(4))
# triality: fix alpha2, cycle alpha1 -> alpha3 -> alpha4 -> alpha1
alpha = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]
Amat = [[Q(alpha[j][i]) for j in range(4)] for i in range(4)]
# invert Amat over Q
def inv(M):
    n = 4; Mx = [list(M[i]) + [Q(1) if i == j else Q(0) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if Mx[r][c] != 0)
        Mx[c], Mx[piv] = Mx[piv], Mx[c]
        d = Mx[c][c]; Mx[c] = [x / d for x in Mx[c]]
        for r in range(n):
            if r != c and Mx[r][c] != 0:
                f = Mx[r][c]; Mx[r] = [x - f * y for x, y in zip(Mx[r], Mx[c])]
    return tuple(tuple(Mx[i][n + j] for j in range(n)) for i in range(n))
Ainv = inv(Amat)
imgs = [alpha[2], alpha[1], alpha[3], alpha[0]]  # T(a1)=a3, T(a2)=a2, T(a3)=a4, T(a4)=a1
Bmat = [[Q(imgs[j][i]) for j in range(4)] for i in range(4)]
tauM = matmul(Bmat, Ainv)
assert matmul(matmul(tauM, tauM), tauM) == tuple(tuple(Q(1) if i == j else Q(0) for j in range(4)) for i in range(4))

gens = [root_perm(M) for M in Wmats] + [root_perm(flipM), root_perm(tauM)]
ident = tuple(range(24))
def pmul(a, b): return tuple(a[b[i]] for i in range(24))
Aut = {ident}; frontier = [ident]
# build inverses of generators for closure speed
def pinv(g):
    invp = [0] * 24
    for i, v in enumerate(g): invp[v] = i
    return tuple(invp)
gen_all = gens + [pinv(g) for g in gens]
while frontier:
    new = []
    for a in frontier:
        for g in gen_all:
            c = pmul(g, a)
            if c not in Aut:
                Aut.add(c); new.append(c)
    frontier = new
Wperms = {root_perm(M) for M in Wmats}
print(f" |W(D4)| = {len(Wperms)} (expect 192); |Aut(D4)| = {len(Aut)} (expect 1152)")

def perm_pair_action(g):
    return pair_action(lambda r: roots[g[roots.index(r)]])

# ---------- census: joint stabilizers + orbits (#272) ----------
masks = np.arange(4096, dtype=np.uint16)
def images_all(sigma, flip):
    y = np.zeros(4096, dtype=np.uint16)
    for i in range(12):
        y |= (((masks >> i) & 1) ^ flip[i]) << sigma[i]
    return y
def census(group):
    stab = np.zeros(4096, dtype=np.int32)
    for g in group:
        sg, fl = perm_pair_action(g)
        stab += (images_all(sg, fl) == masks)
    return stab
stabW = census(sorted(Wperms))
stabA = census(sorted(Aut))
joint = Counter(zip(stabW.tolist(), stabA.tolist()))
print(" joint (|Stab_W|,|Stab_Aut|) histogram:", dict(sorted(joint.items())))
print(" claimed: {(1,2):2880, (1,6):960, (3,6):192, (3,18):64}")
def orbit_count(group):
    parent = list(range(4096))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    gen = [perm_pair_action(g) for g in list(group)[:0]]  # none; use full group below
    for g in group:
        sg, fl = perm_pair_action(g)
        img = images_all(sg, fl)
        for x in range(4096):
            ra, rb = find(x), find(int(img[x]))
            if ra != rb: parent[ra] = rb
    return len({find(x) for x in range(4096)})
print(f" W-orbits: {orbit_count(sorted(Wperms))} (claimed 24); Aut-orbits: {orbit_count(sorted(Aut))} (claimed 12)")

# ---------- admissible involutions ----------
# matrix for each Aut perm (recover from root action on a basis of roots)
basis_idx = [roots.index(v) for v in [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)]]
def perm_to_mat(g):
    cols = [roots[g[i]] for i in basis_idx]
    bas = [roots[i] for i in basis_idx]
    Bm = [[Q(bas[j][i]) for j in range(4)] for i in range(4)]
    Cm = [[Q(cols[j][i]) for j in range(4)] for i in range(4)]
    return matmul(Cm, inv(Bm))
inv_count = 0; admissible = []
for g in sorted(Aut):
    if pmul(g, g) == ident and g != ident:
        inv_count += 1
        # negates a root iff g maps some root to its negative
        negs = any(roots[g[roots.index(r)]] == neg(r) for r in roots)
        if not negs:
            sg, fl = perm_pair_action(g)
            admissible.append((g, len(fixed_masks(sg, fl))))
print(f" nonidentity involutions in Aut(D4): {inv_count} (claimed 139)")
print(f" admissible (negate no root): {len(admissible)} (claimed 12), fixed-transversal counts: {sorted({c for _, c in admissible})} (claimed 512)")
# are the admissible ones exactly the 12 reflections? (perm from the vector action)
def refl_perm2(s):
    out = []
    for r in roots:
        out.append(roots.index(reflect(r, s)))
    return tuple(out)
refl_perms = {refl_perm2(s) for s in S}
adm_perms = {g for g, _ in admissible}
print(f" admissible == the 12 line reflections: {adm_perms == refl_perms}")
np.save('stabW.npy', stabW); np.save('stabA.npy', stabA)
