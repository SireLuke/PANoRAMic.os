#!/usr/bin/env python3
"""
DUAL-009 exhaustive census -- Cosmo's independent Python implementation.

Counts, over ALL 262,144 C7-invariant antipodal transversals of the E8 root
system, the joint distribution of the (kernel, functional-span, quotient)
GF(2)[C7]-module decompositions, following the filed DUAL-006/007
specification (Val, PRs #229/#230). Conventions (root generation order,
the 7-cycle g, orbit-pair enumeration, mask bits) follow the filed
specification so masks align 1:1 with experiments/dual_007/RESULTS.json,
exactly as in Cosmo's verified reproduction (2026-12-02). The linear
algebra path (free-column RREF kernel extraction) is independent of
Val's JavaScript elimination.

Pure Python standard library. No numpy, no network, no writes except its
own checkpoint / result files in the current directory.

STAGE WORDS (type exactly one after the script name):
  selftest   checks the construction against the filed 256-mask pilot
             histogram and the DUAL-009 involution swap (about 30 s).
  run        the full census over all 262,144 masks. Checkpoints every
             4,096 masks to census_checkpoint.json; if the run is
             interrupted, running `run` again resumes where it stopped.
             On completion writes census_result.json.
Extra knob:  --max-masks N   (testing only: stop the census after N masks)

Author: Cosmo (Memory bench), 2026-12-02. Filed-by / Signed-off-by per
house convention on the accompanying PR.
"""
import sys, os, json, time

# ---------- E8 roots, doubled coordinates (filed-spec conventions) ----------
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
def dot(a, b): return sum(x * y for x, y in zip(a, b))   # doubled inner product
def g(v): return (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
assert all(g(g(g(g(g(g(g(v))))))) == v for v in R)          # order divides 7
assert all(g(v) in set(R) for v in R)                        # preserves roots

# ---------- antipodal orbit pairs under g (18 pairs) ----------
seen = set(); O = []
for v in R:
    if v in seen: continue
    orb = []; u = v
    while True:
        orb.append(u); seen.add(u); seen.add(neg(u)); u = g(u)
        if u == v: break
    O.append(orb)
assert len(O) == 18
NMASK = 1 << 18

# ---------- GF(2) helpers (bitsets as Python ints) ----------
def rank_of(vecs):
    piv = {}
    for x in vecs:
        while x:
            h = x.bit_length()
            if h not in piv: piv[h] = x; break
            x ^= piv[h]
    return len(piv)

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

# ---------- one mask: (kernel, functional span, quotient) triples ----------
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
            if dot(a, b) == -4: row |= 1 << j       # antipodal cut <a,b> = -1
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
            if abs(dot(a, b)) == 4: v |= 1 << j     # parity functional of a
        funcs.append(v)
    F = list(pivot_map([v for v in funcs
                        if all(not par(row & v) for row in B)]).values())
    def dims(S):
        if not S: return [0, 0, 0]
        d1 = len(S) - rank_of([act(x) ^ x for x in S])
        d2 = len(S) - rank_of([act(act(act(x))) ^ act(x) ^ x for x in S])
        d3 = len(S) - rank_of([act(act(act(x))) ^ act(act(x)) ^ x for x in S])
        return [d1, d2, d3]
    k = dims(K); f = dims(F); q = [a - b for a, b in zip(k, f)]
    return k, f, q

# ------------------------------------------------------------- selftest
PILOT_Q = {(2,0,0): 96, (1,0,0): 96, (2,3,3): 32, (1,3,0): 16, (1,0,3): 16}
PILOT_K = {(2,0,0): 192, (2,3,3): 64}
def h_mask(m):
    # DUAL-009 involution pair map (verified by Cosmo, 2026-12-02)
    perm = [0,1,2,3,4,5,6,7,8,9,10,11,12,15,14,13,16,17]
    flip = [0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0]
    out = 0
    for i in range(18): out |= (((m >> i) & 1) ^ flip[i]) << perm[i]
    return out

def selftest():
    qh, kh = {}, {}
    for m in range(256):
        k, f, q = run_mask(m)
        qh[tuple(q)] = qh.get(tuple(q), 0) + 1
        kh[tuple(k)] = kh.get(tuple(k), 0) + 1
        k2, f2, q2 = run_mask(h_mask(m))
        assert k2 == [k[0], k[2], k[1]] and f2 == [f[0], f[2], f[1]] \
            and q2 == [q[0], q[2], q[1]], f"involution swap fails at mask {m}"
    assert qh == PILOT_Q, f"quotient histogram mismatch: {qh}"
    assert kh == PILOT_K, f"kernel histogram mismatch: {kh}"
    print("selftest PASS: 256-mask pilot histograms match the filed DUAL-008")
    print("pilot exactly, and the DUAL-009 involution swap holds on all 256.")

# --------------------------------------------------------------- census
CKPT = "census_checkpoint.json"; RESULT = "census_result.json"
def key(t): return ",".join(str(x) for x in t)
def census(max_masks=None):
    total = NMASK if max_masks is None else min(max_masks, NMASK)
    hist = {}; start = 0; t0 = time.time(); done_time = 0.0
    if os.path.exists(CKPT):
        ck = json.load(open(CKPT))
        start = ck["next_mask"]; hist = dict(ck["hist"])
        done_time = ck.get("elapsed", 0.0)
        print(f"resuming at mask {start} ({len(hist)} classes so far)")
    for m in range(start, total):
        k, f, q = run_mask(m)
        kk = f"{key(k)}|{key(f)}|{key(q)}"
        hist[kk] = hist.get(kk, 0) + 1
        if (m + 1) % 4096 == 0 or m + 1 == total:
            el = done_time + time.time() - t0
            tmp = CKPT + ".tmp"
            json.dump({"next_mask": m + 1, "hist": hist, "elapsed": el},
                      open(tmp, "w")); os.replace(tmp, CKPT)
            rate = (m + 1 - start) / max(time.time() - t0, 1e-9)
            eta = (total - m - 1) / rate if rate > 0 else float("inf")
            print(f"  {m+1}/{total} masks, {len(hist)} classes, "
                  f"elapsed {el/60:.1f} min, ETA {eta/60:.1f} min", flush=True)
    el = done_time + time.time() - t0
    swap_ok = True
    for kk, c in hist.items():
        ks, fs, qs = kk.split("|")
        sw = lambda s: (lambda p: f"{p[0]},{p[2]},{p[1]}")(s.split(","))
        if hist.get(f"{sw(ks)}|{sw(fs)}|{sw(qs)}", 0) != c: swap_ok = False
    out = {"masks_counted": total, "joint_histogram": hist,
           "runtime_seconds": round(el, 1),
           "involution_swap_symmetry": swap_ok,
           "implementation": "Cosmo independent Python census (free-column RREF)",
           "spec": "DUAL-006/007 (PR #229/#230), DUAL-009 milestone"}
    json.dump(out, open(RESULT, "w"), indent=1)
    print(f"DONE: {total} masks, {len(hist)} joint classes, "
          f"{el/60:.1f} min. Swap symmetry holds: {swap_ok}")
    print(f"result written to {RESULT}")

if __name__ == "__main__":
    mm = None
    if "--max-masks" in sys.argv:
        mm = int(sys.argv[sys.argv.index("--max-masks") + 1])
    stage = next((a for a in sys.argv[1:] if not a.startswith("--")), "selftest")
    if stage == "selftest": selftest()
    elif stage == "run": census(mm)
    else: print(__doc__)
