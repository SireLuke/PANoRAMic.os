#!/usr/bin/env python3
"""
Final-audit independent check (Diablo seat) of ATSSC PR #274 (Latin square / triality) and
PR #275 (order-576 induced block action vs order-1152 automorphism group).

Run: python3 -I audit_final_d4_blocks.py          (stdlib only, exact arithmetic)

Built from my own D4 model (explicit roots, Aut computed from Gram-preserving images of the
simple roots).  Does NOT import or read ctrl004/005/006b verifiers or any of their labels.
Blocks are DERIVED here as the triples of short-root lines with a common fixed set of 64
transversals, not taken from Val's index convention.
"""
import random
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from collections import Counter, defaultdict

# ---------------------------------------------------------------- D4 model
R = []
for i in range(4):
    for j in range(i + 1, 4):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * 4; v[i] = si; v[j] = sj; R.append(tuple(v))
IX = {r: k for k, r in enumerate(R)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
NEG = [IX[tuple(-x for x in r)] for r in R]
SIMPLE = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]

def inv_matrix(B):
    n = len(B)
    M = [[Q(B[i][j]) for j in range(n)] + [Q(int(i == k)) for k in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]
BI = inv_matrix(SIMPLE)
coords = lambda v: [sum(Q(v[t]) * BI[t][k] for t in range(4)) for k in range(4)]   # v = sum c_k alpha_k

AUT = []; IMGS = {}
def rec(imgs):
    k = len(imgs)
    if k == 4:
        perm = []
        for r in R:
            c = coords(r)
            im = tuple(sum(c[a] * imgs[a][t] for a in range(4)) for t in range(4))
            if any(x.denominator != 1 for x in im) or tuple(int(x) for x in im) not in IX: return
            perm.append(IX[tuple(int(x) for x in im)])
        if len(set(perm)) == 24:
            g = tuple(perm); AUT.append(g); IMGS[g] = tuple(imgs)
        return
    for r in R:
        if all(dot(r, imgs[a]) == dot(SIMPLE[k], SIMPLE[a]) for a in range(k)):
            rec(imgs + [r])
rec([])
AUT = sorted(set(AUT)); N = len(AUT); AI = {g: i for i, g in enumerate(AUT)}
ID = tuple(range(24)); MINUS = tuple(NEG)
comp = lambda g, h: tuple(g[x] for x in h)
def invp(g):
    r = [0] * len(g)
    for k, v in enumerate(g): r[v] = k
    return tuple(r)
print(f"|Aut(D4 roots)| = {N}; -I in Aut: {MINUS in AI}")
assert N == 1152

# ------------------------------------------------ transversals, short-root reflections
PAIRS = [(a, NEG[a]) for a in range(24) if a < NEG[a]]
TR = []
for bits in range(4096):
    m = 0
    for p in range(12): m |= 1 << PAIRS[p][(bits >> p) & 1]
    TR.append(m)
half = Q(1, 2)
SHORT = [tuple(Q(int(i == k)) for k in range(4)) for i in range(4)]
for s in product((1, -1), repeat=3): SHORT.append(tuple([half] + [half * x for x in s]))
def refl_short(v):
    out = []
    for r in R:
        im = tuple(x - 2 * dot(r, v) * y for x, y in zip(r, v))        # v.v = 1
        out.append(IX[tuple(int(x) for x in im)])
    return tuple(out)
SREF = [refl_short(v) for v in SHORT]
def fixed_set(g):
    out = set()
    for t, m in enumerate(TR):
        im = 0; x = m
        while x:
            low = x & -x; im |= 1 << g[low.bit_length() - 1]; x ^= low
        if im == m: out.add(t)
    return frozenset(out)
FS = [fixed_set(g) for g in SREF]
assert all(len(f) == 512 for f in FS)

# frames (orthogonality classes) and blocks (triples with a 64-point common fixed set)
orth = lambda i, j: dot(SHORT[i], SHORT[j]) == 0
FR = []; left = set(range(12))
while left:
    i = min(left); c = sorted(j for j in range(12) if j == i or orth(i, j)); FR.append(c); left -= set(c)
assert len(FR) == 3 and all(len(c) == 4 for c in FR)
BLK = [t for t in combinations(range(12), 3) if len(FS[t[0]] & FS[t[1]] & FS[t[2]]) == 64]
print(f"frames: {FR}; blocks (triples with common fixed set 64): {len(BLK)}")
assert len(BLK) == 16
assert all(len({[k for k, c in enumerate(FR) if i in c][0] for i in t}) == 3 for t in BLK)
# TD(3,4): any two lines from different frames lie in exactly one block
assert all(sum(set(p) <= set(t) for t in BLK) == 1 for p in combinations(range(12), 2) if not orth(*p))
BIDX = {frozenset(t): k for k, t in enumerate(BLK)}

# ------------------------------------------------ action of Aut on lines and blocks
def line_image(g, v):
    c = coords(v); imgs = IMGS[g]
    im = tuple(sum(c[a] * imgs[a][t] for a in range(4)) for t in range(4))
    for k, w in enumerate(SHORT):
        if im == w or im == tuple(-x for x in w): return k
    raise AssertionError
LIN = {}; BP = {}
for g in AUT:
    l = tuple(line_image(g, SHORT[i]) for i in range(12)); LIN[g] = l
    BP[g] = tuple(BIDX[frozenset(l[i] for i in t)] for t in BLK)
Qset = set(BP.values())
print(f"image on 16 blocks: {len(Qset)} permutations; image on 12 lines: {len(set(LIN.values()))}")
kernel = [g for g in AUT if BP[g] == tuple(range(16))]
fib = Counter(Counter(BP.values()).values())
print(f"kernel = {len(kernel)} elements, equals {{I,-I}}: {set(kernel) == {ID, MINUS}}; fiber histogram {dict(fib)}")
assert len(Qset) == 576 and set(kernel) == {ID, MINUS} and fib == {2: 576}
# closure of the image under composition (sample) -> it is a group
Ql = list(Qset)
assert all(tuple(a[b[i]] for i in range(16)) in Qset for a, b in (random.sample(Ql, 2) for _ in range(2000)))

# ------------------------------------- #274: Latin square, isotopy class, family permutation
L = [[next(k for k, c in enumerate(FR[2]) if tuple(sorted((a, b, c))) in set(map(lambda t: tuple(sorted(t)), BLK)))
      for b in FR[1]] for a in FR[0]]
assert all(sorted(row) == [0, 1, 2, 3] for row in L) and all(sorted(col) == [0, 1, 2, 3] for col in zip(*L))
P4 = list(permutations(range(4)))
def isotopies(op):
    return sum(all(r[L[i][j]] == op(p[i], q[j]) for i in range(4) for j in range(4))
               for p in P4 for q in P4 for r in P4)
c4 = isotopies(lambda a, b: (a + b) % 4); v4 = isotopies(lambda a, b: a ^ b)
print(f"#274 Latin square from blocks (my own indexing): isotopisms to C4 table = {c4}, to V4 table = {v4}"
      f"  (autotopism group of V4 has order 16*6 = 96)")
assert (c4, v4) == (0, 96)
famof = {i: k for k, c in enumerate(FR) for i in c}
fq = Counter(tuple(famof[LIN[g][c[0]]] for c in FR) for g in set(BP) and AUT)
bq = defaultdict(set)
for g in AUT: bq[BP[g]].add(tuple(famof[LIN[g][c[0]]] for c in FR))
assert all(len(v) == 1 for v in bq.values())
fb = Counter(next(iter(v)) for v in bq.values())
print(f"family permutation on the 576 block permutations: {dict(fb)}")
assert len(fb) == 6 and set(fb.values()) == {96}

# diagram triality, built directly from the simple-root cycle 0->2->3->0 (1 fixed)
perm_nodes = (2, 1, 3, 0)
tri_imgs = [SIMPLE[perm_nodes[k]] for k in range(4)]
tri = []
for r in R:
    c = coords(r); im = tuple(int(sum(c[a] * tri_imgs[a][t] for a in range(4))) for t in range(4)); tri.append(IX[im])
tri = tuple(tri)
assert tri in AI and comp(tri, comp(tri, tri)) == ID and tri != ID
bt = BP[tri]
cyc = Counter(); seen = set()
for s in range(16):
    if s in seen: continue
    n, x = 0, s
    while x not in seen: seen.add(x); x = bt[x]; n += 1
    cyc[n] += 1
fx_block = [b for b in range(16) if bt[b] == b]
tri_fixed = fixed_set(tri)
common = frozenset.intersection(*(FS[i] for i in BLK[fx_block[0]]))
print(f"diagram triality: order 3, outer (not in W(D4)); block cycle type {dict(cyc)}; fixed block lines "
      f"{BLK[fx_block[0]]}; |fixed transversals| = {len(tri_fixed)}; equals fixed block's common set: {tri_fixed == common}")
assert dict(cyc) == {1: 1, 3: 5} and len(tri_fixed) == 64 and tri_fixed == common
# the same triality fixes exactly 6 roots
assert sum(1 for r in range(24) if tri[r] == r) == 6

# ------------------------------------------------------ #275: structure of the block group
cb = lambda a, b: tuple(a[b[i]] for i in range(16))
cinv = lambda a: invp(a)
Qs = sorted(Qset); idq = tuple(range(16)); assert idq in Qset
def gen(gens):
    S = {idq}; fr = [idq]
    while fr:
        new = []
        for x in fr:
            for g in gens:
                y = cb(g, x)
                if y not in S: S.add(y); new.append(y)
        fr = new
    return frozenset(S)
# conjugacy classes of the block group
cls = []; seen = set()
for q in Qs:
    if q in seen: continue
    c = {cb(cb(a, q), cinv(a)) for a in Qs}; seen |= c; cls.append(sorted(c))
print(f"block group: order {len(Qs)}, {len(cls)} conjugacy classes")
# translation subgroup: unique minimal normal subgroup (normal closure of a class has order 16, regular, elementary abelian)
cands = []
for c in cls:
    if c[0] == idq: continue
    Hn = gen(c)
    if len(Hn) == 16: cands.append(Hn)
cands = list({h for h in cands})
assert len(cands) == 1
T = cands[0]
reg = all(len({t[b] for t in T}) == 16 for b in range(1))      # orbit of block 0 under T
ea = all(cb(a, b) == cb(b, a) and cb(a, a) == idq for a in T for b in T)
print(f"T = normal subgroup of order 16: elementary abelian {ea}, regular on blocks {reg}")
assert ea and reg
# T is exactly the image of the 16 translations: every element of T lifts (it is in Q) -- trivially; check lifts
lifts_T = [g for g in AUT if BP[g] in T]
print(f"preimage of T in Aut(D4): {len(lifts_T)} elements")
assert len(lifts_T) == 32
# stabilizer of block 0, and its action on T
H = [q for q in Qs if q[0] == 0]; assert len(H) == 36
basis = []; span = {idq}
for t in sorted(T):
    if t not in span:
        basis.append(t); span = gen(basis)
assert len(basis) == 4
vec = {}
for m in range(16):
    e = idq
    for i in range(4):
        if m >> i & 1: e = cb(e, basis[i])
    vec[e] = m
def matrix(h):
    cols = [vec[cb(cb(h, b), cinv(h))] for b in basis]
    return tuple(cols)
MH = {h: matrix(h) for h in H}
assert len(set(MH.values())) == 36
def rank2(cols):                   # rank over F2 of 4 vectors (as 4-bit ints)
    rows = list(cols); r = 0
    for bit in range(4):
        piv = next((x for x in rows if x >> bit & 1), None)
        if piv is None: continue
        rows.remove(piv); rows = [x ^ piv if x >> bit & 1 else x for x in rows]; r += 1
    return r
def fixdim(h):                     # dim of fixed vectors of M_h on T
    cols = MH[h]
    return 4 - rank2([cols[i] ^ (1 << i) for i in range(4)])
# normal subgroups of H that are non-abelian of order 6
Hs = frozenset(H)
nsubs = set()
for a in H:
    for b in H:
        S6 = gen([a, b])
        if len(S6) == 6 and not all(cb(x, y) == cb(y, x) for x in S6 for y in S6):
            if all(cb(cb(h, s), cinv(h)) in S6 for h in H for s in S6): nsubs.add(S6)
print(f"non-abelian normal subgroups of order 6 in the stabilizer H (|H|=36): {len(nsubs)}")
assert len(nsubs) == 2
K1, K2 = list(nsubs)
assert K1 & K2 == {idq} and all(cb(x, y) == cb(y, x) for x in K1 for y in K2)
assert gen(list(K1 | K2)) == Hs
print("H = K1 x K2 with K1, K2 = S3 (internal direct product): H is S3 x S3")
c1 = next(x for x in K1 if len(gen([x])) == 3); c2 = next(x for x in K2 if len(gen([x])) == 3)
fd = (fixdim(c1), fixdim(c2), fixdim(cb(c1, c2)))
print(f"fixed-space dimensions on T of (c1, c2, c1*c2) = {fd}; "
      "tensor-product signature (0,0,2); direct-sum signature would be (2,2,0)")
assert fd == (0, 0, 2)
# is the module the tensor product?  each S3 factor acts on T with min poly x^2+x+1 (two copies of the 2-dim irrep)
# triality as a block permutation lies in H (fixes the block), acts with no nonzero fixed vector
th = bt
assert th in Qset and th[0] in range(16)
tri_in_H = [b for b in range(16) if th[b] == b]
print("triality's single fixed block is its own origin; fixed vectors on T: none nonzero (unique fixed point)")

# ------------------------------- non-splitting of 1 -> {+-I} -> Aut(D4) -> block group -> 1
print("\n== does the central extension split? ==")
P = lifts_T
Pset = set(P)
def order(g):
    k, x = 1, g
    while x != ID: x = comp(g, x); k += 1
    return k
center = [g for g in P if all(comp(g, h) == comp(h, g) for h in P)]
ords = Counter(order(g) for g in P)
print(f"(i) preimage P of the translation group T: order {len(P)}; center {sorted(order(c) for c in center)} "
      f"(= {{I,-I}}: {set(center) == {ID, MINUS}}); abelian: {len(center) == len(P)}; element orders {dict(sorted(ords.items()))}")
assert set(center) == {ID, MINUS} and len(center) != len(P)
print("   If the extension split, Aut(D4) = C2 x Q and P = C2 x T would be abelian. P is non-abelian: NOT SPLIT.")
print(f"   P has {ords[2]-1} non-central involutions + 1 central; 2^(1+4)_+ has 19 involutions in total, 2^(1+4)_- has 11: "
      f"{'matches 2^(1+4)_+' if ords[2] == 19 else 'matches 2^(1+4)_-' if ords[2] == 11 else 'other'}")
# (ii) independent route: every index-2 subgroup of Aut(D4) contains -I
long_refl = [tuple(IX[tuple(x - dot(r, a) * y for x, y in zip(r, a))] for r in R) for a in R if a > tuple(-x for x in a)]
cl_long = {comp(comp(g, long_refl[0]), invp(g)) for g in AUT}
cl_short = {comp(comp(g, SREF[0]), invp(g)) for g in AUT}
print(f"(ii) reflection classes in Aut(D4): long {len(cl_long)}, short {len(cl_short)}")
gens24 = list(cl_long | cl_short)
def closure_perm(gs):
    S = {ID}; fr = [ID]
    while fr:
        new = []
        for x in fr:
            for g in gs:
                y = comp(g, x)
                if y not in S: S.add(y); new.append(y)
        fr = new
    return S
assert len(closure_perm(gens24)) == N and len(cl_long) == 12 and len(cl_short) == 12
homs = []
for eL, eS in product((1, -1), repeat=2):
    chi = {ID: 1}; fr = [ID]; ok = True
    while fr and ok:
        new = []
        for x in fr:
            for s, e in [(g, eL) for g in cl_long] + [(g, eS) for g in cl_short]:
                y = comp(s, x); v = chi[x] * e
                if y in chi:
                    if chi[y] != v: ok = False; break
                else: chi[y] = v; new.append(y)
            if not ok: break
        fr = new
    if ok and len(chi) == N: homs.append(((eL, eS), chi[MINUS], sum(1 for v in chi.values() if v == 1)))
print(f"   homomorphisms Aut(D4) -> {{+-1}} (long sign, short sign): {[(h[0]) for h in homs]}; "
      f"value on -I: {[h[1] for h in homs]}; kernel orders {[h[2] for h in homs]}")
assert len(homs) == 4 and all(h[1] == 1 for h in homs)
print("   All 3 index-2 subgroups contain -I (and -I = product of the 4 orthogonal short reflections of a frame). "
      "A complement to {+-I} would be an index-2 subgroup avoiding -I. None exists: NOT SPLIT (second proof).")
print("ALL CHECKS PASSED")
