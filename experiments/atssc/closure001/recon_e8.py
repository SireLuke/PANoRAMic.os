#!/usr/bin/env python3
"""Independent reconstruction: ATSSC-007 (PR #278) E8 computational controls.

Model matched to ctrl007/verify.py: roots scaled x2 as integer vectors:
(+-2,+-2,0^6) permutations (112) and (+-1)^8 with an even number of -1 entries
(128); 240 roots, 120 antipodal pairs (rep = root > -root).

Families (exactly as in #278; NOT an exhaustive enumeration of E8 involutions):
1. Diagonal sign actions with an even number of negative coordinates: 128.
2. Products of subsets of a fixed frame of 8 mutually orthogonal roots
   (2e_{2m} +- 2e_{2m+1} in scaled coords, m=0..3): 256.

For each element: induced action on the 120 pairs; n = number of pairs mapped
to themselves with a swap (= pairs of roots negated by the element, i.e. pairs
{v,-v} with g(v) = -v). The GF(2) fixed-transversal system (one equation
x_i + x_j = b per pair) is solved by my own elimination; the claim is:
the system is consistent (an invariant transversal exists) iff n == 0,
i.e. every nonidentity involution in both families negates at least one root
and hence preserves no antipodal transversal.
"""
import itertools
from collections import Counter

R = set()
for i, j in itertools.combinations(range(8), 2):
    for a, b in itertools.product((-2, 2), repeat=2):
        v = [0] * 8; v[i] = a; v[j] = b
        R.add(tuple(v))
R.update(v for v in itertools.product((-1, 1), repeat=8) if v.count(-1) % 2 == 0)
R = sorted(R)
assert len(R) == 240
neg = lambda v: tuple(-x for x in v)
B = [v for v in R if v > neg(v)]
assert len(B) == 120
idx = {}
for i, v in enumerate(B):
    idx[v] = (i, 0); idx[neg(v)] = (i, 1)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

def pair_action(f):
    a = [idx[f(v)] for v in B]
    assert len({j for j, _ in a}) == 120
    return a

def solve(a):
    """GF(2) elimination on rows (1<<i)^(1<<j) with RHS bit at position 120."""
    piv = {}
    mask = (1 << 120) - 1
    bad = False
    for i, (j, b) in enumerate(a):
        r = (1 << i) ^ (1 << j) ^ (b << 120)
        while r & mask:
            k = (r & mask).bit_length() - 1
            if k not in piv:
                piv[k] = r; break
            r ^= piv[k]
        else:
            bad |= bool(r)
    return len(piv), not bad

def negated_pairs(a):
    return sum(1 for i, (j, b) in enumerate(a) if j == i and b == 1)

# ---- family 1: diagonal even sign actions ----
H = Counter()
for k in range(0, 9, 2):
    for J in itertools.combinations(range(8), k):
        Js = set(J)
        a = pair_action(lambda v: tuple(-x if i in Js else x for i, x in enumerate(v)))
        n = negated_pairs(a)
        rank, ok = solve(a)
        assert ok == (n == 0)
        H[(k, n, rank, ok)] += 1
print("diagonal even-sign census (k=#neg coords, n=#negated pairs, rank, consistent):")
for item in sorted(H.items()): print("  ", item)
print("  claimed: (0,0,0,T):1 (2,2,44,F):28 (4,12,48,F):70 (6,30,44,F):28 (8,120,0,F):1")

# ---- family 2: frame reflection products ----
S = []
for i in range(0, 8, 2):
    for b in (-2, 2):
        v = [0] * 8; v[i] = 2; v[i + 1] = b
        S.append(tuple(v))
assert all(dot(s, t) == 0 for s, t in itertools.combinations(S, 2))
def reflect(v, s):
    d = dot(v, s); assert d % 4 == 0
    return tuple(x - (d // 4) * y for x, y in zip(v, s))
H = Counter()
for k in range(9):
    for J in itertools.combinations(range(8), k):
        def f(v, J=J):
            for j in J: v = reflect(v, S[j])
            return v
        a = pair_action(f)
        n = negated_pairs(a)
        rank, ok = solve(a)
        assert ok == (k == 0)
        assert n >= k
        H[(k, n, rank, ok)] += 1
print("frame-product census (k=#reflections, n=#negated pairs, rank, consistent):")
for item in sorted(H.items()): print("  ", item)
print("  claimed: (0,0,0,T):1 (1,1,28,F):8 (2,2,44,F):28 (3,3,52,F):56 (4,4,56,F):56 "
      "(4,12,48,F):14 (5,13,52,F):56 (6,30,44,F):28 (7,63,28,F):8 (8,120,0,F):1")
print("NOTE: these two families (128 + 256 elements, overlapping) are the families "
      "tested in #278; they are not an exhaustive enumeration of E8 involutions.")
