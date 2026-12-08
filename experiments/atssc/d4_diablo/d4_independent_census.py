#!/usr/bin/env python3
"""
Independent D4 antipodal-transversal census (Diablo seat), ATSSC follow-up to CTRL-003.
Run: python3 -I d4_independent_census.py        (stdlib only, exact integers, ~1 min)

Derived from scratch: explicit root vectors +-e_i +-e_j in Z^4.  Does NOT import or use
orbit_count.py, verify_a3_census.py, or any preliminary D4 result.  All invariant counts
are explicit enumeration over the 4096 transversals; a separately written pair-orbit
formula 2^k is compared against them.  PRELIMINARY / uncertified; keep separate from
CTRL-003 certification.
"""
import random
from fractions import Fraction
from collections import Counter, defaultdict
random.seed(1206)

# ------------------------------------------------------------------ root system
R = []
for i in range(4):
    for j in range(i + 1, 4):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * 4; v[i] = si; v[j] = sj; R.append(tuple(v))
IX = {r: k for k, r in enumerate(R)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
NEG = [IX[tuple(-x for x in r)] for r in R]
assert len(R) == 24 and all(dot(r, r) == 2 for r in R)
SIMPLE = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1)]   # alpha2 central

def inv_matrix(B):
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
Bi = inv_matrix(SIMPLE)
COORD = [[sum(r[t] * Bi[t][k] for t in range(4)) for k in range(4)] for r in R]   # r = sum c_k alpha_k
assert all(c.denominator == 1 for row in COORD for c in row)

AUT = []
def rec(imgs):
    k = len(imgs)
    if k == 4:
        perm = []
        for ci in COORD:
            im = tuple(sum(ci[a] * imgs[a][t] for a in range(4)) for t in range(4))
            if im not in IX: return
            perm.append(IX[im])
        if len(set(perm)) == 24: AUT.append(tuple(perm))
        return
    for r in R:
        if all(dot(r, imgs[a]) == dot(SIMPLE[k], SIMPLE[a]) for a in range(k)):
            rec(imgs + [r])
rec([])
AUT = sorted(set(AUT))
N = len(AUT)
ID = tuple(range(24))
comp = lambda g, h: tuple(g[x] for x in h)
def inv(g):
    r = [0] * 24
    for k, v in enumerate(g): r[v] = k
    return tuple(r)
AI = {g: k for k, g in enumerate(AUT)}
MINUS = tuple(NEG)
print(f"|Aut(Phi)| computed = {N}; -1 in Aut: {MINUS in AI}")
assert N == 1152 and ID in AI and MINUS in AI

def reflection(a):
    return tuple(IX[tuple(x - dot(r, a) * y for x, y in zip(r, a))] for r in R)
def closure(gens):
    S = {ID}; fr = [ID]
    while fr:
        new = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in S: S.add(y); new.append(y)
        fr = new
    return frozenset(S)
WGEN = [reflection(a) for a in SIMPLE]
W = closure(WGEN)
print(f"|W(D4)| = {len(W)}; -1 in W: {MINUS in W}; index of W in Aut = {N // len(W)}")
assert len(W) == 192 and MINUS in W and W <= set(AUT)
WI = [g in W for g in AUT]

# w0 = -1 in D4 (so -w0 = identity: the A3 'Nebe = -w0' mechanism is void here)
POS = [k for k, c in enumerate(COORD) if all(x >= 0 for x in c)]
assert len(POS) == 12
w0 = [w for w in W if all(NEG[p] in {w[q] for q in POS} and w[p] in [NEG[q] for q in POS] for p in POS)]
print("w0 == -1:", w0 == [MINUS])

# ------------------------------------------------------------ transversals + action
PAIRS = [(a, NEG[a]) for a in range(24) if a < NEG[a]]
assert len(PAIRS) == 12
TR = []
for bits in range(4096):
    m = 0
    for p in range(12): m |= 1 << PAIRS[p][(bits >> p) & 1]
    TR.append(m)
TI = {m: k for k, m in enumerate(TR)}
assert len(TI) == 4096

def tables(g):
    out = []
    for b in range(3):
        arr = [0] * 256
        for byte in range(1, 256):
            low = byte & -byte
            arr[byte] = arr[byte ^ low] | (1 << g[8 * b + low.bit_length() - 1])
        out.append(arr)
    return out
TAB = [tables(g) for g in AUT]
def act(gi, m):
    t0, t1, t2 = TAB[gi]
    return t0[m & 255] | t1[(m >> 8) & 255] | t2[m >> 16]

FIX = []                       # FIX[gi] = frozenset of transversal ids fixed by AUT[gi]
stabW = [0] * 4096; stabA = [0] * 4096
total_fix = 0
for gi in range(N):
    f = [ti for ti, m in enumerate(TR) if act(gi, m) == m]
    FIX.append(frozenset(f))
    total_fix += len(f)
    for ti in f:
        stabA[ti] += 1
        if WI[gi]: stabW[ti] += 1
hist = Counter(zip(stabW, stabA))
print("\n== census of 4096 transversals ==")
print("joint stabilizer histogram (|Stab_W|,|Stab_Aut|): count")
for k, v in sorted(hist.items()): print("  ", k, ":", v)

def orbit_partition(gens):
    seen = [False] * 4096; orbs = []
    gi_list = [AI[g] for g in gens]
    for t in range(4096):
        if seen[t]: continue
        seen[t] = True; st = [t]; o = [t]
        while st:
            x = st.pop()
            for gi in gi_list:
                y = TI[act(gi, TR[x])]
                if not seen[y]: seen[y] = True; st.append(y); o.append(y)
        orbs.append(o)
    return orbs
# a generating set of Aut: W's reflections plus random elements until closure is all of Aut
AGEN = list(WGEN)
while len(closure(AGEN)) != N: AGEN.append(random.choice(AUT))
print("Aut generated by", len(AGEN), "elements (4 reflections + extras)")
for name, gens, order, stab in (("W", WGEN, len(W), stabW), ("Aut", AGEN, N, stabA)):
    orbs = orbit_partition(gens)
    for o in orbs:
        assert len({stab[t] for t in o}) == 1 and len(o) * stab[o[0]] == order     # orbit-stabilizer
    burn = sum(len(FIX[gi]) for gi in range(N) if (name == "Aut" or WI[gi]))
    assert burn % order == 0 and burn // order == len(orbs)
    print(f"{name}: {len(orbs)} orbits (Burnside agrees); sizes {sorted(Counter(len(o) for o in orbs).items())}")

# ------------------------------------------------ independent pair-orbit formula 2^k
def formula(gis):
    """0 if some element maps a root to its negative, else 2^(#orbits on the 12 antipodal pairs)"""
    gens = [AUT[g] for g in gis]
    H = closure(gens) if gens else frozenset([ID])
    if any(h[r] == NEG[r] for h in H for r in range(24)): return 0
    seen = set(); k = 0
    for r in range(24):
        if r in seen: continue
        orb = {h[r] for h in H}; orb |= {NEG[x] for x in orb}
        seen |= orb; k += 1
    return 2 ** k

# ---------------------------------------------------------- conjugacy classes of Aut
INV = [inv(g) for g in AUT]
cls_of = [-1] * N; classes = []
for gi in range(N):
    if cls_of[gi] >= 0: continue
    members = {AI[comp(comp(a, AUT[gi]), INV[ai])] for ai, a in enumerate(AUT)}
    for m in members: cls_of[m] = len(classes)
    classes.append(sorted(members))
print(f"\nconjugacy classes of Aut(D4): {len(classes)} (sizes sum {sum(map(len, classes))})")

def order(g):
    k, x = 1, g
    while x != ID: x = comp(g, x); k += 1
    return k
ORD = [order(g) for g in AUT]
def trace(g):
    M = [COORD[IX[SIMPLE[k]]] for k in range(4)]    # placeholder to keep shape; real trace below
    # image of alpha_k expressed in simple roots
    return sum(COORD[g[IX[SIMPLE[k]]]][k] for k in range(4))
def cyc_type(g):
    seen = set(); out = []
    for s in range(24):
        if s in seen: continue
        n, x = 0, s
        while x not in seen: seen.add(x); x = g[x]; n += 1
        out.append(n)
    return tuple(sorted(out, reverse=True))
def admissible(g): return all(g[r] != NEG[r] for r in range(24))

# ------------------------------------------------------------------- involutions
invs = [gi for gi in range(N) if ORD[gi] == 2]
print(f"\n== involutions: {len(invs)} ==")
rows = []
for ci, mem in enumerate(classes):
    if ORD[mem[0]] != 2: continue
    g = AUT[mem[0]]
    fx = len(FIX[mem[0]])
    assert all(len(FIX[m]) == fx for m in mem)
    rows.append((len(mem), WI[mem[0]], trace(g), sum(1 for r in range(24) if g[r] == r),
                 admissible(g), fx))
    assert fx == formula([mem[0]])
print("class size | in W | trace | fixed roots | admissible | #fixed transversals")
for r in sorted(rows, reverse=True): print("  ", *r)
adm_inv = [gi for gi in invs if admissible(AUT[gi])]
print(f"admissible involutions: {len(adm_inv)}; inadmissible: {len(invs) - len(adm_inv)}")

# intersections of fixed sets of admissible involutions
print("\n== intersections of admissible-involution fixed sets ==")
pair = Counter()
for a in range(len(adm_inv)):
    for b in range(a + 1, len(adm_inv)):
        ga, gb = adm_inv[a], adm_inv[b]
        inter = len(FIX[ga] & FIX[gb])
        H = closure([AUT[ga], AUT[gb]])
        assert inter == formula([ga, gb])
        prod = AI[comp(AUT[ga], AUT[gb])]
        pair[(cls_of[ga], cls_of[gb], len(H), ORD[prod], inter)] += 1
print("(class_a, class_b, |<a,b>|, order(ab), |F_a ∩ F_b|) : #unordered pairs")
for k, v in sorted(pair.items()): print("  ", k, ":", v)
union = frozenset().union(*[FIX[g] for g in adm_inv])
allint = frozenset(range(4096))
for g in adm_inv: allint &= FIX[g]
print(f"union of the {len(adm_inv)} fixed sets: {len(union)}; common intersection of all: {len(allint)}")
cover = Counter(sum(1 for g in adm_inv if t in FIX[g]) for t in range(4096))
print("transversals by number of admissible involutions fixing them:", dict(sorted(cover.items())))

# ------------------------------------------------ order three: inner vs triality
cosets = {}
for gi in range(N):
    key = frozenset(AI[comp(AUT[gi], w)] for w in W)
    cosets.setdefault(key, len(cosets))
print(f"\nW-cosets in Aut: {len(cosets)} (quotient order 6, expect S3)")
o3 = [gi for gi in range(N) if ORD[gi] == 3]
print(f"== elements of order 3: {len(o3)} ==")
inner3 = [gi for gi in o3 if WI[gi]]; outer3 = [gi for gi in o3 if not WI[gi]]
print(f"inner (in W): {len(inner3)}   outer / triality (not in W): {len(outer3)}")
print("class size | triality? | trace | fixed roots | pair-orbits k | #invariant transversals (enum / 2^k)")
for ci, mem in enumerate(classes):
    if ORD[mem[0]] != 3: continue
    g = AUT[mem[0]]
    fp = sum(1 for r in range(24) if g[r] == r)
    k = len(FIX[mem[0]]).bit_length() - 1
    assert 2 ** k == len(FIX[mem[0]]) == formula([mem[0]])
    print("  ", len(mem), (not WI[mem[0]]), trace(g), fp, k, len(FIX[mem[0]]))
# triality elements of other orders mapping to a 3-cycle in the quotient
tri_any = [gi for gi in range(N)
           if len({AI[comp(AUT[gi], w)] for w in list(W)[:1]}) and not WI[gi]
           and ORD[gi] % 3 == 0]
print("outer elements whose order is divisible by 3:", len(tri_any),
      " orders:", dict(Counter(ORD[g] for g in tri_any)))

# subgroups of order 3: pairs {g, g^2}
sg3 = {frozenset([g, AI[comp(AUT[g], AUT[g])]]) for g in o3}
print(f"subgroups of order 3: {len(sg3)} (inner {sum(1 for s in sg3 if WI[next(iter(s))])}, "
      f"triality {sum(1 for s in sg3 if not WI[next(iter(s))])})")

# which transversals have an order-3 stabilizer element; do triality fixers coincide with inner?
fix_inner = set(); fix_tri = set()
for g in inner3: fix_inner |= FIX[g]
for g in outer3: fix_tri |= FIX[g]
print(f"transversals fixed by some inner order-3: {len(fix_inner)}; by some triality order-3: {len(fix_tri)}; both: {len(fix_inner & fix_tri)}")
st3 = Counter()
for t in range(4096):
    c3 = sum(1 for g in o3 if t in FIX[g])
    st3[c3] += 1
print("transversals by number of order-3 elements fixing them:", dict(sorted(st3.items())))

# intersections: triality fixed set vs admissible involution fixed sets
print("\n== triality element  x  admissible involution (all pairs) ==")
tri_rep = Counter()
for g in outer3:
    for a in adm_inv:
        H = closure([AUT[g], AUT[a]])
        inter = len(FIX[g] & FIX[a])
        assert inter == formula([g, a])
        tri_rep[(cls_of[g], cls_of[a], len(H), inter)] += 1
print("(class_g, class_a, |<g,a>|, |F_g ∩ F_a|) : #ordered pairs")
for k, v in sorted(tri_rep.items()): print("  ", k, ":", v)

# global agreement of the 2^k formula with enumeration on every cyclic subgroup
bad = sum(1 for gi in range(N) if len(FIX[gi]) != formula([gi]))
print(f"\ncyclic subgroups: formula vs enumeration mismatches over all {N} elements: {bad}")
assert bad == 0

# ------------------------------- identification of the 12 admissible involutions (F4)
half = Fraction(1, 2)
shorts = [tuple(Fraction(int(i == k)) for k in range(4)) for i in range(4)]
for signs in __import__("itertools").product((1, -1), repeat=3):
    shorts.append(tuple([half] + [half * s for s in signs]))       # (1/2)(1,+-1,+-1,+-1): 8 up to sign
assert len(shorts) == 12
def refl_short(v):
    vv = dot(v, v); assert vv == 1
    out = []
    for r in R:
        c = 2 * dot(r, v) / vv
        im = tuple(x - c * y for x, y in zip(r, v))
        assert all(Fraction(x).denominator == 1 for x in im)
        out.append(IX[tuple(int(x) for x in im)])
    return tuple(out)
SR = {refl_short(v): v for v in shorts}
assert set(SR) == {AUT[g] for g in adm_inv}
print("\n== F4 identification ==")
print("the 12 admissible involutions are exactly the reflections in the 12 short-root lines of F4:", True)
assert all(not WI[g] for g in adm_inv)
for a in range(len(adm_inv)):
    for b in range(a + 1, len(adm_inv)):
        va, vb = SR[AUT[adm_inv[a]]], SR[AUT[adm_inv[b]]]
        inter = len(FIX[adm_inv[a]] & FIX[adm_inv[b]])
        c = abs(dot(va, vb))
        assert (c == 0 and inter == 0) or (c == half and inter == 64)
print("pairwise |F_a ∩ F_b| = 0 iff short roots orthogonal, = 64 iff |cos| = 1/2: verified on all 66 pairs")
print("long-root (D4) reflections, in W, map their own root to its negative: inadmissible (above: class of 12, trace 2, 6 fixed roots)")

# =====================================================================================
# PART 2: complete admissible class, F4 geometry, independently checkable predictions
# =====================================================================================
print("\n================ PART 2 ================")
A = adm_inv                                   # the 12 admissible involutions (indices into AUT)
V = {gi: SR[AUT[gi]] for gi in A}             # their short-root vectors
orth = lambda a, b: dot(V[a], V[b]) == 0

# ---- P1-P4: the four predictions, asserted from enumeration AND from closed form
n_orth = sum(1 for i in range(12) for j in range(i + 1, 12) if orth(A[i], A[j]))
n_non = 66 - n_orth
cover2 = Counter(sum(1 for g in A if t in FIX[g]) for t in range(4096))
assert (n_orth, n_non) == (18, 48)
assert all(len(FIX[a] & FIX[b]) == (0 if orth(a, b) else 64) for a in A for b in A if a != b)
assert cover2 == {1: 3072, 3: 1024}
print("P1 3072 transversals fixed by exactly one admissible involution: verified")
print("P2 1024 fixed by exactly three: verified")
print("P3 48 non-orthogonal pairs, each |F_a & F_b| = 64: verified")
print("P4 18 orthogonal pairs, each |F_a & F_b| = 0: verified")

# ---- three frames of four mutually orthogonal short lines = cosets of W in Aut
comp_of = {}
for gi in A:
    key = frozenset(AI[comp(AUT[gi], w)] for w in W)
    comp_of[gi] = key
frames = defaultdict(list)
for gi in A: frames[comp_of[gi]].append(gi)
assert sorted(len(v) for v in frames.values()) == [4, 4, 4]
assert all(orth(a, b) for fr in frames.values() for a in fr for b in fr if a != b)
assert all(not orth(a, b) for f1 in frames.values() for f2 in frames.values() if f1 is not f2
           for a in f1 for b in f2)
print("\nthe 12 short lines form 3 frames of 4 mutually orthogonal lines; frame = coset of W in Aut;")
print("orthogonal  <=>  same frame  <=>  empty common fixed set (18 = 3 x C(4,2) pairs); 48 = 3 x 4 x 4 cross-frame pairs")

# ---- closed-form derivation of P1..P4 (needs only: 12 lines, 3 frames of 4, |F|=512, 64 per non-orth pair)
non_partners = 8                                   # lines outside own frame
a2_through_line = non_partners // 2                # each A2 through a line contains 2 of them
exactly_one_per_line = 512 - a2_through_line * 64
assert 12 * exactly_one_per_line == 3072
A2s = {}
for i in range(12):
    for j in range(i + 1, 12):
        a, b = A[i], A[j]
        if orth(a, b): continue
        Hg = closure([AUT[a], AUT[b]])
        assert len(Hg) == 6
        trio = frozenset(AI[h] for h in Hg if h in {AUT[x] for x in A})
        assert len(trio) == 3
        A2s[trio] = None
assert len(A2s) == 16 and 16 * 64 == 1024
print(f"closed form: 12 x (512 - 4 x 64) = 3072; 16 A2 short subsystems x 64 = 1024: matches")

# ---- every 3-fold-fixed transversal belongs to exactly one A2; sets disjoint; = fixed set of the rotation
union3 = set(); rot_classes = set()
for trio in A2s:
    a, b, c = sorted(trio)
    common = FIX[a] & FIX[b] & FIX[c]
    assert common == FIX[a] & FIX[b] and len(common) == 64
    assert not (union3 & common); union3 |= common
    rot = AI[comp(AUT[a], AUT[b])]
    assert ORD[rot] == 3 and not WI[rot] and FIX[rot] == common         # rotation is triality, F_g = common set
    rot_classes.add(cls_of[rot])
assert union3 == {t for t in range(4096) if sum(1 for g in A if t in FIX[g]) == 3}
assert len(rot_classes) == 1
tri32 = {gi for gi in range(N) if ORD[gi] == 3 and not WI[gi] and len(FIX[gi]) == 64}
rots = {AI[comp(AUT[a], AUT[b])] for i, a in enumerate(A) for b in A if a != b and not orth(a, b)}
assert rots == tri32 and len(tri32) == 32
print("each of the 16 A2 short subsystems: its 3 reflections share exactly the 64 transversals fixed by its order-3 rotation;")
print("these 16 sets are disjoint and cover the 1024; the 32 rotations are exactly the 32-element triality class (6 fixed roots)")

# ---- geometry of one admissible involution tau = s_v :  fixed roots form A3,  F_tau = 64 x 2^3
for a in A:
    g = AUT[a]
    fixed_roots = [r for r in range(24) if g[r] == r]
    assert len(fixed_roots) == 12 and all(dot(R[r], V[a]) == 0 for r in fixed_roots)
    ipd = Counter(dot(R[fixed_roots[0]], R[r]) for r in fixed_roots)
    assert dict(ipd) == {2: 1, 1: 4, 0: 2, -1: 4, -2: 1}           # root-system invariants of A3
    others = [r for r in range(24) if g[r] != r]
    assert all(g[r] != NEG[r] for r in others)                      # pairs swapped, never negated
    restr = Counter(frozenset(r for r in fixed_roots if (TR[t] >> r) & 1) for t in FIX[a])
    assert len(restr) == 64 and set(restr.values()) == {8}
print("\neach admissible tau = s_v: roots orthogonal to v form A3 (12 roots, fixed pointwise); the other 12 roots form 6 pairs")
print("swapped in 3 orbits; F_tau restricts onto ALL 64 A3 transversals, each with 2^3 extensions: 64 x 8 = 512")

# ---- group generated by the whole class; relation to W
Wshort = closure([AUT[a] for a in A])
print(f"\ngroup generated by the 12 admissible involutions: order {len(Wshort)}; |W_long ∩ W_short| = {len(Wshort & W)}")
print("normal in Aut:", all(frozenset(comp(comp(x, h), inv(x)) for h in Wshort) == Wshort for x in [AUT[0], AUT[100], AUT[777]]))

# ---- all subsets of the class: which have a common invariant transversal?
bits = [sum(1 << t for t in FIX[g]) for g in A]
inter = [0] * 4096; inter[0] = (1 << 4096) - 1
for m in range(1, 4096):
    low = (m & -m).bit_length() - 1
    inter[m] = inter[m & (m - 1)] & bits[low]
pc = lambda x: bin(x).count("1")
tabl = Counter()
for m in range(1, 4096):
    tabl[(pc(m), pc(inter[m]))] += 1
print("\n(|S|, |common fixed set|) : #subsets S of the 12 admissible involutions (nonempty S, nonzero rows only)")
for (sz, c), v in sorted(tabl.items()):
    if c: print("  ", (sz, c), ":", v)
maxne = max(sz for (sz, c) in tabl if c)
print("largest S with a common invariant transversal:", maxne)
print("DONE (preliminary, uncertified)")
