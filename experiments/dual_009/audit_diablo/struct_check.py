#!/usr/bin/env python3
"""Diablo audit: structural checks on h, A, and the mask action. Written from the
brief/spec, not copied from Cosmo's or Val's runners. stdlib + numpy."""
import random, json
import numpy as np

# ---- spec: E8 roots in doubled coordinates, in the filed enumeration order ----
R = []
for i in range(8):
    for j in range(i + 1, 8):
        for a in (-2, 2):
            for b in (-2, 2):
                v = [0] * 8; v[i] = a; v[j] = b; R.append(tuple(v))
for k in range(256):
    v = tuple(-1 if (k >> i) & 1 else 1 for i in range(8))
    if sum(x < 0 for x in v) % 2 == 0:
        R.append(v)
assert len(R) == 240 and len(set(R)) == 240
Rs = set(R)
neg = lambda v: tuple(-x for x in v)
g = lambda v: (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
h = lambda v: (v[0], v[6], v[5], v[4], v[3], v[2], v[1], v[7])
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

# every root has norm 8 (=4*2), all inner products in {-8,-4,0,4,8}
assert all(dot(a, a) == 8 for a in R)
assert {dot(a, b) for a in R for b in R} == {-8, -4, 0, 4, 8}
assert all(g(v) in Rs and h(v) in Rs for v in R)
# h g h^-1 = g^-1 on every root (g^-1 = g^6)
def gpow(v, n):
    for _ in range(n): v = g(v)
    return v
assert all(h(h(v)) == v for v in R)
assert all(h(g(h(v))) == gpow(v, 6) for v in R), "h g h != g^-1"
print("h: involution, preserves roots, h g h = g^-1 on all 240 roots: OK")
# h is a coordinate permutation: parity
print("h permutation of coordinates (0..7):", [h(tuple(range(8)))])  # sanity

# ---- orbit pairs in the filed order ----
seen = set(); O = []
for v in R:
    if v in seen: continue
    orb = []; u = v
    while True:
        orb.append(u); seen.add(u); seen.add(neg(u)); u = g(u)
        if u == v: break
    O.append(orb)
assert len(O) == 18
sizes = [len(o) for o in O]
allones = (1,) * 8
ao = [i for i, o in enumerate(O) if o == [allones]]
print("orbit sizes by pair index:", sizes)
print("index of the all-ones pair (size-1 orbit):", ao)
print("integer-root pairs are indices 0..7; half-integer pairs 8..17")
for i in range(18):
    kind = "int" if max(abs(x) for x in O[i][0]) == 2 else "half"
    assert kind == ("int" if i < 8 else "half")

# ---- induced action of h on orbit pairs, with choice flips ----
where = {}
for i, o in enumerate(O):
    for v in o:
        where[v] = (i, 0); where[neg(v)] = (i, 1)
pm = []
for i, o in enumerate(O):
    j, f = where[h(o[0])]
    # consistency: all elements of orbit map to the same (j, f)
    assert all(where[h(v)] == (j, f) for v in o)
    pm.append((j, f))
print("pair map (target, flip):", pm)
perm = [j for j, f in pm]; flip = [f for j, f in pm]
cosmo_perm = [0,1,2,3,4,5,6,7,8,9,10,11,12,15,14,13,16,17]
cosmo_flip = [0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0]
val_pairmap = [[0,0],[1,1],[2,0],[3,1],[4,0],[5,1],[6,0],[7,0],[8,0],[9,0],[10,0],[11,0],[12,0],[15,0],[14,0],[13,0],[16,0],[17,0]]
print("matches Cosmo's h_mask tables:", perm == cosmo_perm and flip == cosmo_flip)
print("matches Val's pairMap:", [list(x) for x in pm] == val_pairmap)
print("Val formula swap_bits(13,15) ^ 0x2a  <->  flips on pairs:", [i for i in range(18) if (0x2a >> i) & 1])

# ---- mask-level maps over the full population ----
M = np.arange(1 << 18, dtype=np.int64)
ALL = (1 << 18) - 1
H = np.zeros_like(M)
for s in range(18):
    H |= (((M >> s) & 1) ^ flip[s]) << perm[s]
A = M ^ ALL
assert (H[H] == M).all(), "H not an involution"
assert (H[A] == A[H]).all(), "H, A do not commute"
fa, fh, fah = int((A == M).sum()), int((H == M).sum()), int((A[H] == M).sum())
print("fixed masks: A", fa, " H", fh, " AH", fah)
orb = np.minimum.reduce([M, A, H, A[H]])
print("number of Klein-four orbits:", len(np.unique(orb)), "(expect 65536)")
# smallest explanation of freeness
print("H free because pair 1 is self-mapped with flip:", pm[1])
print("AH free because pair", ao[0], "is self-mapped with NO flip:", pm[ao[0]])

# ---- root-level transport check: h(P_m) == P_{H(m)} for random masks, all 18 bits ----
def P_of(m):
    S = set()
    for i, o in enumerate(O):
        S.update(neg(v) for v in o) if (m >> i) & 1 else S.update(o)
    return S
random.seed(20261202)
bad = 0
for m in [random.getrandbits(18) for _ in range(3000)] + [0, ALL, 1 << 8, 1 << 17]:
    Pm = P_of(m)
    assert len(Pm) == 120 and not any(neg(v) in Pm for v in Pm)
    assert all(g(v) in Pm for v in Pm)
    if {h(v) for v in Pm} != P_of(int(H[m])): bad += 1
    if {neg(v) for v in Pm} != P_of(int(A[m])): bad += 1
print("root-level transport mismatches over 3004 masks (h and negation):", bad)

# ---- analytic derivation of the flips (so the table is understood, not just trusted) ----
# integer-root orbits: h sends (d; a,b) -> (d; b,a): flip iff a != b
print("done")
