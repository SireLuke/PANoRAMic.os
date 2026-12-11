#!/usr/bin/env python3
"""
Independent audit (Diablo seat) of ATSSC / DUAL-CTRL-003 (PR #268): orbit criterion
and generator-based counter experiments/atssc/orbit_count.py.

Usage: python3 -I audit_ctrl003.py <path/to/orbit_count.py> <path/to/independent_a3_audit.py>

The counter under test is imported from the path given (never rewritten).  All
reference counts come from brute force over explicit transversals, computed here.
Stdlib only.
"""
import sys, io, contextlib, importlib.util, random
from itertools import product
from fractions import Fraction
from collections import Counter

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

OC = load(sys.argv[1], "orbit_count")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    A3 = load(sys.argv[2], "a3audit")          # my own CTRL-002 audit (98 subgroups)
count = OC.count_invariant
random.seed(20261206)

# ------------------------------------------------------------------ 0. PR's own test
with contextlib.redirect_stdout(io.StringIO()) as _o:
    OC.self_test()
print("0. PR self_test():", _o.getvalue().strip())

# ------------------------------------------- 1. brute-force oracle on abstract (X,j,H)
def brute(partner, gens):
    """number of transversals fixed by every generator, by explicit enumeration"""
    n = len(partner)
    pairs = [(i, partner[i]) for i in range(n) if i < partner[i]]
    cnt = 0
    for bits in product((0, 1), repeat=len(pairs)):
        T = {p[b] for p, b in zip(pairs, bits)}
        if all({g[x] for x in T} == T for g in gens):
            cnt += 1
    return cnt

def rand_centralizer_elt(m):
    """random permutation of 2m points commuting with j(2a)=2a+1: pair perm + flips"""
    pi = list(range(m)); random.shuffle(pi)
    f = [random.randint(0, 1) for _ in range(m)]
    g = [0] * (2 * m)
    for a in range(m):
        for b in (0, 1):
            g[2 * a + b] = 2 * pi[a] + (b ^ f[a])
    return g

def conj_relabel(partner, gens):
    n = len(partner)
    r = list(range(n)); random.shuffle(r)
    ri = [0] * n
    for i, v in enumerate(r): ri[v] = i
    p2 = [r[partner[ri[x]]] for x in range(n)]
    g2 = [[r[g[ri[x]]] for x in range(n)] for g in gens]
    return p2, g2

trials = mism = admissible = 0
byk = Counter()
for m in range(0, 7):
    for _ in range(1500 if m <= 5 else 300):
        gens = [rand_centralizer_elt(m) for _ in range(random.randint(0, 3))]
        partner = [i ^ 1 for i in range(2 * m)]
        partner, gens = conj_relabel(partner, gens)     # scramble labels
        b = brute(partner, gens)
        c = count(partner, gens)
        trials += 1
        if b != c: mism += 1
        if c: admissible += 1; byk[c] += 1
print(f"1. random abstract actions (m=0..6 pairs, 0-3 gens, relabelled): {trials} trials, "
      f"{admissible} admissible, mismatches vs brute force: {mism}")
print("   admissible counts seen:", dict(sorted(byk.items())))
assert mism == 0

# --------------------------------------------------- 2. exhaustive on small groups
# every subgroup of the full centralizer for m=3 (hyperoctahedral B3, order 48)
def comp(g, h): return tuple(g[h[k]] for k in range(len(h)))
m = 3
allel = []
for pi in __import__("itertools").permutations(range(m)):
    for f in product((0, 1), repeat=m):
        g = [0] * (2 * m)
        for a in range(m):
            for b in (0, 1): g[2 * a + b] = 2 * pi[a] + (b ^ f[a])
        allel.append(tuple(g))
I6 = tuple(range(6))
def closure(gs):
    S = {I6}; fr = [I6]
    while fr:
        new = []
        for x in fr:
            for g in gs:
                y = comp(g, x)
                if y not in S: S.add(y); new.append(y)
        fr = new
    return frozenset(S)
subs = {frozenset([I6])}
ch = True
while ch:
    ch = False
    for H in list(subs):
        for g in allel:
            K = closure(list(H) + [g])
            if K not in subs: subs.add(K); ch = True
bad = 0
for H in subs:
    partner = [i ^ 1 for i in range(6)]
    if brute(partner, list(H)) != count(partner, list(H)): bad += 1
print(f"2. all {len(subs)} subgroups of B3 (centralizer of j on 6 points): mismatches {bad}")
assert bad == 0

# ------------------------------------------- 3. comparison with CTRL-002 98-subgroup census
NEG = list(A3.NEG)
tab = Counter(); bad = 0
for H in A3.subs:
    brute_n = sum(all(A3.act(h, T) == T for h in H) for T in A3.TRANS)
    all_gens = count(NEG, [list(h) for h in H])
    gens = []; cur = frozenset([A3.ID])
    for g in sorted(H):
        if g not in cur:
            gens.append(g); cur = A3.gen_sub(gens)
    c_min = count(NEG, [list(g) for g in gens])
    rg = []; el = list(H)
    while A3.gen_sub(rg) != H:
        rg.append(random.choice(el))
    c_rand = count(NEG, [list(g) for g in rg])
    if not (brute_n == all_gens == c_min == c_rand): bad += 1
    tab[(len(H), c_min)] += 1
print(f"3. A3: generator counter vs brute force vs CTRL-002 table, {len(A3.subs)} subgroups, "
      f"mismatches: {bad}")
print("   (|H|, count): #subgroups ->", dict(sorted(tab.items())))
assert bad == 0
assert tab[(1, 64)] == 1 and tab[(2, 16)] == 3 and tab[(3, 4)] == 4
assert sum(v for (o, c), v in tab.items() if c) == 8

# ------------------------------------------------------------- 4. malformed-input battery
def outcome(partner, gens):
    try:
        return "value:%r" % (count(partner, gens),)
    except ValueError: return "ValueError"
    except TypeError: return "TypeError"
    except Exception as e: return type(e).__name__

cases = [
    ("empty X, no gens (expect 1)", [], []),
    ("empty X, empty-perm gen (expect 1)", [], [[]]),
    ("empty X, nonempty gen (expect reject)", [], [[0]]),
    ("odd n", [0], []),
    ("fixed point in j", [0, 1], []),
    ("j not involution", [1, 2, 0], []),
    ("j out of range", [1, 5], []),
    ("j negative index", [-1, 0], []),
    ("j duplicate", [1, 1], []),
    ("gen wrong length", [1, 0], [[0]]),
    ("gen not a permutation", [1, 0], [[0, 0]]),
    ("gen out of range", [1, 0], [[0, 2]]),
    ("gen negative", [1, 0], [[-1, 0]]),
    ("gen not commuting with j", [1, 0, 3, 2], [[0, 2, 1, 3]]),
    ("gen is flat perm not list of perms", [1, 0, 3, 2], [0, 1, 2, 3]),
    ("gens = None", [1, 0], None),
    ("j = None", None, []),
    ("j float entries", [1.0, 0.0], []),
    ("gen float entries", [1, 0], [[1.0, 0.0]]),
    ("j bool entries", [True, False], []),
    ("j str entries", ["1", "0"], []),
    ("gens as iterator", [1, 0, 3, 2], iter([[1, 0, 2, 3]])),
    ("gens as tuple of tuples", (1, 0, 3, 2), ((1, 0, 2, 3),)),
    ("identity + repeated gens", [1, 0, 3, 2], [[0, 1, 2, 3]] * 3),
    ("valid, j itself as generator (expect 0)", [1, 0, 3, 2], [[1, 0, 3, 2]]),
]
print("4. malformed / edge-input battery:")
for name, p, g in cases:
    print(f"   {name:46s} -> {outcome(p, g)}")
# the one safety property that matters: invalid actions never return a number
for name, p, g in cases:
    if "expect reject" in name or name in (
        "odd n", "fixed point in j", "j not involution", "j out of range", "j negative index",
        "j duplicate", "gen wrong length", "gen not a permutation", "gen out of range",
        "gen negative", "gen not commuting with j"):
        assert not outcome(p, g).startswith("value"), name

# ------------------------------------------------------ 5. D4 smoke test of the counter
def d4_roots():
    R = []
    for i in range(4):
        for j in range(i + 1, 4):
            for si in (1, -1):
                for sj in (1, -1):
                    v = [0] * 4; v[i] = si; v[j] = sj; R.append(tuple(v))
    return R
R = d4_roots(); IX = {r: i for i, r in enumerate(R)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
neg = lambda v: tuple(-x for x in v)
NEG4 = [IX[neg(r)] for r in R]
simple = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]
def inv(B):
    n = len(B)
    M = [[Fraction(B[i][j]) for j in range(n)] + [Fraction(int(i == k)) for k in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]
Bi = inv(simple)
coords = [[sum(r[t] * Bi[t][k] for t in range(4)) for k in range(4)] for r in R]
AUT4 = []
def rec(imgs):
    k = len(imgs)
    if k == 4:
        perm = []
        for ci in coords:
            im = tuple(sum(ci[a] * imgs[a][t] for a in range(4)) for t in range(4))
            if im not in IX: return
            perm.append(IX[im])
        if len(set(perm)) == 24: AUT4.append(tuple(perm))
        return
    for r in R:
        if all(dot(r, imgs[a]) == dot(simple[k], simple[a]) for a in range(k)):
            rec(imgs + [r])
rec([])
print(f"5. D4 root system: |Aut(Phi)| computed = {len(AUT4)} (expect 1152); -1 in Aut: "
      f"{tuple(NEG4) in set(AUT4)}")
assert len(AUT4) == 1152
AUT4S = set(AUT4)
def cyc_order(g):
    k, x = 1, g
    ident = tuple(range(24))
    while x != ident: x = tuple(g[i] for i in x); k += 1
    return k
tally = Counter()
for g in AUT4:
    tally[(cyc_order(g), count(NEG4, [list(g)]))] += 1
print("   cyclic subgroups <g> over all 1152 elements: (order, #invariant transversals) : #elements")
for kv in sorted(tally.items()): print("     ", kv)
# brute-force cross-check on a random sample (4096 transversals each)
def brute4(gens):
    pairs = [(i, NEG4[i]) for i in range(24) if i < NEG4[i]]
    c = 0
    for bits in range(1 << 12):
        T = [pairs[p][(bits >> p) & 1] for p in range(12)]
        Ts = set(T)
        if all(all(g[x] in Ts for x in T) for g in gens): c += 1
    return c
bad = 0; sample = random.sample(AUT4, 60)
for g in sample:
    if brute4([g]) != count(NEG4, [list(g)]): bad += 1
for _ in range(40):
    g1, g2 = random.sample(AUT4, 2)
    if brute4([g1, g2]) != count(NEG4, [list(g1), list(g2)]): bad += 1
print(f"   brute-force cross-check on 60 cyclic + 40 two-generator subgroups: mismatches {bad}")
assert bad == 0
print("ALL CHECKS PASSED")
