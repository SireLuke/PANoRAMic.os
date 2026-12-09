#!/usr/bin/env python3
"""Independent reconstruction: D4 triality action (ctrl004/005) and the
order-576 block action with geometric lifts (ctrl006b). Own code throughout;
Aut(D4) rebuilt from generators (W(D4) + diagram flip + triality) as rational
matrices, tracked alongside root permutations."""
import itertools
from collections import Counter
from fractions import Fraction as Q

roots = set()
for i, j in itertools.combinations(range(4), 2):
    for a, b in itertools.product((-1, 1), repeat=2):
        v = [0] * 4; v[i] = a; v[j] = b
        roots.add(tuple(v))
roots = sorted(roots)
neg = lambda v: tuple(-x for x in v)
B = [v for v in roots if v > neg(v)]
idx = {}
for i, r in enumerate(B):
    idx[r] = (i, 0); idx[neg(r)] = (i, 1)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
S = [tuple(2 if i == j else 0 for i in range(4)) for j in range(4)] + \
    [(1,) + s for s in itertools.product((-1, 1), repeat=3)]
def reflect(r, s):
    d = dot(r, s); assert d % 2 == 0
    return tuple(x - (d // 2) * y for x, y in zip(r, s))
def pair_action(f):
    a = [idx[f(r)] for r in B]
    return tuple(j for j, _ in a), tuple(b for _, b in a)
def apply_mask(sigma, flip, x):
    y = 0
    for i in range(12):
        y |= (((x >> i) & 1) ^ flip[i]) << sigma[i]
    return y
def fixed_masks(sigma, flip):
    return {x for x in range(4096) if apply_mask(sigma, flip, x) == x}
acts = [pair_action(lambda r, s=s: reflect(r, s)) for s in S]
F = [fixed_masks(*a) for a in acts]
classes = [[0, 1, 2, 3], [4, 7, 9, 10], [5, 6, 8, 11]]
triples = [I for I in itertools.combinations(range(12), 3)
           if len(set.intersection(*(F[i] for i in I))) == 64]
assert len(triples) == 16
blocks = [tuple(sorted((classes[0][a], classes[1][b], classes[2][a ^ b ^ 3])))
          for a, b in itertools.product(range(4), repeat=2)]
assert set(blocks) == set(triples)
lookup = {t: i for i, t in enumerate(blocks)}

# ---- matrices over Q ----
def matmul(A, Bm):
    return tuple(tuple(sum(A[i][k] * Bm[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def apply_mat(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) for i in range(4))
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
IDM = tuple(tuple(Q(1) if i == j else Q(0) for j in range(4)) for i in range(4))
def root_perm(M):
    out = []
    for r in roots:
        v = apply_mat(M, tuple(Q(x) for x in r))
        assert all(x.denominator == 1 for x in v)
        out.append(roots.index(tuple(int(x) for x in v)))
    return tuple(out)
def pmul(a, b): return tuple(a[b[i]] for i in range(24))
def pinv(g):
    iv = [0] * 24
    for i, v in enumerate(g): iv[v] = i
    return tuple(iv)

Wmats = []
for p in itertools.permutations(range(4)):
    for signs in itertools.product((1, -1), repeat=4):
        if signs.count(-1) % 2 == 0:
            M = [[Q(0)] * 4 for _ in range(4)]
            for i in range(4): M[p[i]][i] = Q(signs[i])
            Wmats.append(tuple(tuple(row) for row in M))
flipM = tuple(tuple(Q(1) if i == j and i < 3 else Q(-1) if i == j else Q(0) for j in range(4)) for i in range(4))
alpha = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]
Amat = tuple(tuple(Q(alpha[j][i]) for j in range(4)) for i in range(4))
imgs = [alpha[2], alpha[1], alpha[3], alpha[0]]
Bmat = tuple(tuple(Q(imgs[j][i]) for j in range(4)) for i in range(4))
tauM = matmul(Bmat, inv(Amat))
assert matmul(matmul(tauM, tauM), tauM) == IDM

gensM = Wmats + [flipM, tauM]
genP = [root_perm(M) for M in gensM]
genpairs = list(zip(genP, gensM)) + [(pinv(g), inv(M)) for g, M in zip(genP, gensM)]
ident = tuple(range(24))
AutM = {ident: IDM}; frontier = [ident]
while frontier:
    new = []
    for a in frontier:
        for g, M in genpairs:
            c = pmul(g, a)
            if c not in AutM:
                AutM[c] = matmul(M, AutM[a]); new.append(c)
    frontier = new
print(f"|Aut(D4)| = {len(AutM)} (claimed 1152)")

def line_perm(M):
    out = []
    for s in S:
        v = apply_mat(M, tuple(Q(x) for x in s))
        for j, w in enumerate(S):
            if v == tuple(Q(x) for x in w) or v == tuple(Q(-x) for x in w):
                out.append(j); break
        else:
            raise AssertionError("line not mapped to a line")
    return tuple(out)

# ---- triality checks (ctrl004/005) ----
tau_line = line_perm(tauM)
cyc = Counter()
seen = set()
for i in range(12):
    if i not in seen:
        orb = set(); x = i
        while x not in orb:
            orb.add(x); x = tau_line[x]
        seen |= orb; cyc[len(orb)] += 1
print(f"triality line action cycle structure: {dict(cyc)} (claimed four 3-cycles, no fixed line)")
tau_act = pair_action(lambda r: roots[root_perm(tauM)[roots.index(r)]])
tau_fix = fixed_masks(*tau_act)
print(f"triality fixed transversals: {len(tau_fix)} (claimed 64)")
joint = Counter(len(tau_fix & F[i]) for i in range(12))
print(f"|Fix(tau) & Fix(refl_i)| distribution over i: {dict(joint)} (claimed three 64s, nine 0s)")
# block action of tau
def block_perm(M):
    l = line_perm(M)
    return tuple(lookup[tuple(sorted(l[i] for i in t))] for t in blocks)
tau_bp = block_perm(tauM)
seen = set(); orb_sizes = []
for i in range(16):
    if i not in seen:
        orb = set(); x = i
        while x not in orb:
            orb.add(x); x = tau_bp[x]
        seen |= orb; orb_sizes.append(len(orb))
print(f"triality block orbits: {sorted(orb_sizes)} (claimed [1,3,3,3,3,3])")
fixed_blocks = [blocks[i] for i in range(16) if tau_bp[i] == i]
inter = set.intersection(*(F[i] for i in fixed_blocks[0])) if fixed_blocks else set()
print(f"fixed block: {fixed_blocks}; Fix(tau) == its triple intersection: {tau_fix == inter} (claimed True)")

# ---- block action of all Aut (ctrl006b) ----
images = {}
kernel = []
for g, M in AutM.items():
    p = block_perm(M)
    images.setdefault(p, []).append(g)
    if p == tuple(range(16)): kernel.append(g)
print(f"block image size: {len(images)} (claimed 576)")
print(f"fiber histogram: {dict(Counter(len(v) for v in images.values()))} (claimed {{2: 576}})")
minus = tuple(roots.index(neg(r)) for r in roots)
print(f"kernel == {{identity, -I}}: {set(kernel) == {ident, minus}} (size {len(kernel)}, claimed 2)")
translations = [tuple(((a ^ u) * 4 + (b ^ v)) for a, b in itertools.product(range(4), repeat=2))
                for u, v in itertools.product(range(4), repeat=2)]
print(f"XOR translations realized: {sum(p in images for p in translations)}/16 (claimed 16)")
linear = set()
for p in images:
    q = tuple(x ^ p[0] for x in p)
    cols = [q[1 << i] for i in range(4)]
    ok = True
    for x in range(16):
        y = 0
        for i in range(4):
            if (x >> i) & 1: y ^= cols[i]
        if q[x] != y: ok = False; break
    assert ok, "offset-removed action not linear"
    linear.add(q)
print(f"linear image size: {len(linear)} (claimed 36); affine offsets: {len({p[0] for p in images})} (claimed 16)")
# expected GL(2,2) x GL(2,2) tensor action (definition as in ctrl006b)
GL = [p for p in itertools.permutations(range(4)) if p[0] == 0]
expected = set()
for h in GL:
    for k in GL:
        c, d = k[1], k[2]
        expected.add(tuple((((h[a] if c & 1 else 0) ^ (h[b] if d & 1 else 0)) * 4 +
                            ((h[a] if c & 2 else 0) ^ (h[b] if d & 2 else 0)))
                           for a, b in itertools.product(range(4), repeat=2)))
print(f"linear image == GL(2,2)xGL(2,2) tensor set: {linear == expected} (|expected| = {len(expected)})")
# family quotient
family = {i: k for k, c in enumerate(classes) for i in c}
fam = {}
for p in images:
    # induced class permutation from any lift: use block containing class representatives
    # well-definedness checked across all Aut elements below instead
    pass
famcount = Counter()
welldef = True
for g, M in AutM.items():
    l = line_perm(M)
    q = tuple(family[l[c[0]]] for c in classes)
    if any(family[l[i]] != q[k] for k, c in enumerate(classes) for i in c):
        welldef = False
    p = block_perm(M)
    if p in famcount and famcount[p] != q: welldef = False
    famcount[p] = q
print(f"family permutation well-defined per block perm: {welldef}")
fc = Counter(famcount.values())
print(f"family quotient: {len(fc)} distinct permutations, each hit by {sorted(set(fc.values()))} block perms (claimed 6, each 96)")
