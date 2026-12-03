#!/usr/bin/env python3
"""Diablo audit evaluator. Independent route:
  * kernel components via stacked ranks: k_p = 120 - rank([B ; p(g)])   (no kernel basis extraction)
  * functional-span components via ranks of images p(g)F                (no isotypic idempotents / no act() loops)
  * model-independent option: --model cartan builds E8 from the Cartan matrix and uses an
    order-7 Coxeter element of an A6 subdiagram as g (no coordinates, no filed enumeration).
Usage: eval_audit.py coord|cartan  N  [labels.txt]
"""
import sys, random, time
import numpy as np

# ------------------------------------------------------------------ models
def coord_model():
    R = []
    for i in range(8):
        for j in range(i + 1, 8):
            for a in (-2, 2):
                for b in (-2, 2):
                    v = [0] * 8; v[i] = a; v[j] = b; R.append(tuple(v))
    for k in range(256):
        v = tuple(-1 if (k >> i) & 1 else 1 for i in range(8))
        if sum(x < 0 for x in v) % 2 == 0: R.append(v)
    V = np.array(R, dtype=np.int64)
    IP = (V @ V.T) // 4
    idx = {v: i for i, v in enumerate(R)}
    gfun = lambda v: (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
    gidx = [idx[gfun(v)] for v in R]
    return R, IP, gidx

def cartan_model():
    # Bourbaki E8: edges 1-3,3-4,4-5,5-6,6-7,7-8,2-4
    C = 2 * np.eye(8, dtype=np.int64)
    for a, b in [(1,3),(3,4),(4,5),(5,6),(6,7),(7,8),(2,4)]:
        C[a-1, b-1] = C[b-1, a-1] = -1
    simple = [tuple(int(i == j) for j in range(8)) for i in range(8)]
    roots = set(simple); frontier = list(simple)
    def refl(beta, i):
        c = int(np.array(beta) @ C[:, i])
        out = list(beta); out[i] -= c
        return tuple(out)
    while frontier:
        new = []
        for b in frontier:
            for i in range(8):
                r = refl(b, i)
                if r not in roots: roots.add(r); new.append(r)
        frontier = new
    pos = sorted(roots)
    R = sorted(roots | {tuple(-x for x in r) for r in roots})
    assert len(R) == 240, len(R)
    V = np.array(R, dtype=np.int64)
    IP = V @ C @ V.T
    idx = {v: i for i, v in enumerate(R)}
    # Coxeter element of the A6 subdiagram {1,3,4,5,6,7}: c = s1 s3 s4 s5 s6 s7
    def cox(v):
        for i in [6, 5, 4, 3, 2, 0]:   # apply s7 first ... s1 last (0-based indices 6,5,4,3,2,0)
            v = refl(v, i)
        return v
    gidx = [idx[cox(v)] for v in R]
    # order check
    cur = list(range(240))
    for n in range(1, 8):
        cur = [gidx[c] for c in cur]
        if cur == list(range(240)): assert n == 7, n; break
    else: raise SystemExit("not order 7")
    return R, IP, gidx

# ------------------------------------------------------------------ setup
def build(model):
    R, IP, gidx = coord_model() if model == "coord" else cartan_model()
    idx = {v: i for i, v in enumerate(R)}
    negidx = [idx[tuple(-x for x in v)] for v in R]
    seen = set(); orbits = []
    for i in range(240):
        if i in seen: continue
        orb = []; u = i
        while True:
            orb.append(u); seen.add(u); seen.add(negidx[u]); u = gidx[u]
            if u == i: break
        orbits.append(orb)
    assert len(orbits) == 18 and sorted(len(o) for o in orbits) == [1] + [7] * 17
    base = [r for o in orbits for r in o]
    opos = [k for k, o in enumerate(orbits) for _ in o]
    posof = {r: j for j, r in enumerate(base)}
    perm = [posof[gidx[r]] for r in base]
    Gm = np.zeros((120, 120), dtype=np.uint8)
    for j in range(120): Gm[perm[j], j] = 1
    G2 = (Gm.astype(np.int32) @ Gm) & 1; G3 = (G2 @ Gm) & 1
    I = np.eye(120, dtype=np.uint8)
    Mp = {  # p(g) matrices over GF(2); order (trivial, U=x^3+x+1, U*=x^3+x^2+1)
        0: (Gm ^ I),
        1: (G3 ^ Gm ^ I).astype(np.uint8),
        2: (G3 ^ G2 ^ I).astype(np.uint8)}
    base_a = np.array(base)
    # parity functionals: |<a,b>| == 1 over base positions (sign independent), deduped
    Fm = (np.abs(IP[:, base_a]) == 1).astype(np.uint8)
    Func = np.unique(Fm, axis=0)
    return dict(R=R, IP=IP, negidx=np.array(negidx), orbits=orbits, base=base_a,
                opos=np.array(opos), perm=perm, Mp=Mp, Func=Func, Gm=Gm)

def ints(M):
    P = np.packbits(M.astype(np.uint8), axis=1)
    return [int.from_bytes(r.tobytes(), "big") for r in P]

def rank_of(rows, piv=None):
    piv = {} if piv is None else piv
    r = 0
    for x in rows:
        while x:
            h = x.bit_length()
            p = piv.get(h)
            if p is None: piv[h] = x; r += 1; break
            x ^= p
    return r

def basis_rows(M):
    piv = {}; keep = []
    for k, x in enumerate(ints(M)):
        y = x
        while y:
            h = y.bit_length(); p = piv.get(h)
            if p is None: piv[h] = y; keep.append(k); break
            y ^= p
    return M[keep]

class Eval:
    def __init__(self, model):
        self.s = build(model)
        s = self.s
        self.Mp_int = {k: ints(m) for k, m in s["Mp"].items()}
        self.Mp_piv = {}
        for k, rows in self.Mp_int.items():
            piv = {}; rk = rank_of(rows, piv); self.Mp_piv[k] = (piv, rk)
        self.Sb = basis_rows(s["Func"])          # basis of the full functional span S
        self.rS = len(self.Sb)
    def B_of(self, mask):
        s = self.s
        sign = (mask >> s["opos"]) & 1
        P = np.where(sign == 1, s["negidx"][s["base"]], s["base"])
        return (s["IP"][np.ix_(P, P)] == -1).astype(np.uint8)
    def label(self, mask, alt=False):
        s = self.s
        B = self.B_of(mask)
        assert (B == B.T).all() and not B.diagonal().any()
        Brows = ints(B)
        rkB = rank_of(list(Brows))
        k = []
        for p in range(3):
            piv, rk = self.Mp_piv[p]
            r = rk + rank_of(Brows, dict(piv))       # rank of [p(g) ; B]
            k.append(120 - r)
        dimK = 120 - rkB
        assert sum(k) == dimK, ("K not C7-semisimple-compatible", k, dimK)
        assert rkB % 2 == 0
        # functionals lying in K
        Bf = (B.astype(np.int32) @ s["Func"].T.astype(np.int32)) & 1
        Fk = s["Func"][~Bf.any(axis=0)]
        if len(Fk):
            dimF = rank_of(ints(Fk))
            f = []
            for p in range(3):
                img = (Fk.astype(np.int32) @ s["Mp"][p].T.astype(np.int32)) & 1
                f.append(dimF - rank_of(ints(img.astype(np.uint8))))
        else:
            dimF, f = 0, [0, 0, 0]
        assert sum(f) == dimF
        q = [a - b for a, b in zip(k, f)]
        assert all(x >= 0 for x in q)
        lab = "|".join(",".join(map(str, t)) for t in (k, f, q))
        if not alt: return lab
        # alternative F' = (span of ALL functionals) ∩ K
        N = (B.astype(np.int32) @ self.Sb.T.astype(np.int32)) & 1          # 120 x rS
        dimF2 = self.rS - rank_of(ints(N.T.copy() if False else N))        # rows of N are in c-space (rS bits)
        f2 = []
        for p in range(3):
            Np = np.vstack([N, (s["Mp"][p].astype(np.int32) @ self.Sb.T.astype(np.int32)) & 1]).astype(np.uint8)
            f2.append(self.rS - rank_of(ints(Np)))
        q2 = [a - b for a, b in zip(k, f2)]
        lab2 = "|".join(",".join(map(str, t)) for t in (k, f2, q2))
        return lab, lab2

if __name__ == "__main__":
    model = sys.argv[1]; N = 0 if sys.argv[2] == "full" else int(sys.argv[2])
    lab_file = sys.argv[3] if len(sys.argv) > 3 else None
    E = Eval(model)
    print("model", model, "| functional span dim:", E.rS, "| unique functionals:", len(E.s["Func"]))
    random.seed(7)
    if sys.argv[2] == "full":
        masks = list(range(1 << 18))
    else:
        masks = list(range(256)) + [1 << i for i in range(8, 18)] + [(1 << 18) - 1] \
            + [random.getrandbits(18) for _ in range(N)]
    ref = open(lab_file).read().split("\n") if lab_file else None
    t0 = time.time(); hist = {}; mism = []
    for n, m in enumerate(masks):
        lab = E.label(m)
        hist[lab] = hist.get(lab, 0) + 1
        if ref is not None and ref[m] != lab: mism.append((m, ref[m], lab))
        if sys.argv[2] == "full" and (n + 1) % 32768 == 0:
            print(f"  {n+1} masks, {time.time()-t0:.0f}s, mismatches so far {len(mism)}", flush=True)
    dt = time.time() - t0
    print(f"{len(masks)} masks in {dt:.1f}s ({1000*dt/len(masks):.1f} ms/mask)")
    if ref is not None: print("per-mask mismatches vs reference labels:", len(mism), mism[:3])
    for k in sorted(hist): print(f"  {k:28s} {hist[k]}")
