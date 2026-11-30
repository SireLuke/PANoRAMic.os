"""RGGE-E2A: exact dihedral control frames for RGGE.

Author: Cosmo (Memory bench). Audit: Veldora. Certification: maintainer.

E2-A of the RGGE-006 sketch, authorized by Veldora 2026-11-30 with a
mathematical amendment that this module is built to honour:

  THEOREM (Veldora). Any prefix-dependent root-permutation schedule with
  fixed contraction weights is a bijection on addresses (recover the
  digits sequentially through the inverse permutations), hence its
  complete point set equals the fixed frame's point set, at any depth.

E2-A is therefore an exact CONTROL, not a separation contender. Its
depth-3 minimum separation is predicted, theorem-grade, to equal the
filed RGGE-002 fixed-frame baseline 0.055728090000841134. A deviation
is a diagnostic failure until explained. Address reordering must never
be reported as a separation improvement (RGGE-005 fence).

Construction (Veldora's recommended realization; her 1-indexed
coordinates 1-8 map to 0-indexed 0-7 here):
  coords 0-2: order-3 cyclic permutation
  coords 3-4: quarter-turn
  coords 5-6: quarter-turn
  coord 7:    unchanged
The two quarter-turns give the generator EVEN sign parity, so it
preserves the even-parity (+-1)^8 root family. The single-quarter-turn
variant (odd sign parity) is preserved as an adversarial control: the
root validator must reject it explicitly.

Stage words (words typed after the script path, not files):
  checks             group presentation + root-action validation
  verify             depth-2 exhaustive + depth-3 sampled bijection
  verify-exhaustive  all 13,824,000 depth-3 addresses, streamed
  census             exact minimum separation in Q(sqrt(5)) arithmetic
"""
import json
import math
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rgge_001"))
from rgge import ROOTS  # noqa: E402  (240 doubled E8 roots, norm^2 8)

ROOT_INDEX = {r: i for i, r in enumerate(ROOTS)}
NROOTS = len(ROOTS)
LAM = (3 - math.sqrt(5)) / 2  # phi^-2, the RGGE contraction ratio
BASELINE_MIN_SEP = 0.055728090000841134  # RGGE-002 fixed frame, depth 3


# ---------------------------------------------------------------------
# Signed permutations of the 8 coordinates: y[i] = sign[i] * x[perm[i]]
# ---------------------------------------------------------------------
class SP:
    __slots__ = ("perm", "sign")

    def __init__(self, perm, sign):
        self.perm = tuple(perm)
        self.sign = tuple(sign)

    def __eq__(self, other):
        return (isinstance(other, SP) and self.perm == other.perm
                and self.sign == other.sign)

    def __hash__(self):
        return hash((self.perm, self.sign))

    def __repr__(self):
        return f"SP(perm={self.perm}, sign={self.sign})"


IDENT = SP(range(8), (1,) * 8)


def compose(f, h):
    """f after h."""
    return SP([h.perm[f.perm[i]] for i in range(8)],
              [f.sign[i] * h.sign[f.perm[i]] for i in range(8)])


def inverse(f):
    pinv = [0] * 8
    for i, p in enumerate(f.perm):
        pinv[p] = i
    return SP(pinv, [f.sign[pinv[j]] for j in range(8)])


def power(f, k):
    out = IDENT
    for _ in range(k):
        out = compose(f, out)
    return out


def apply(f, vec):
    return tuple(f.sign[i] * vec[f.perm[i]] for i in range(8))


def induced_perm(f):
    """Root-index permutation induced by f, or (None, witness) if some
    root leaves the root set. Witness is (root, image) for the first
    offending root."""
    out = []
    for r in ROOTS:
        img = apply(f, r)
        j = ROOT_INDEX.get(img)
        if j is None:
            return None, (r, img)
        out.append(j)
    if len(set(out)) != NROOTS:
        return None, ("non-bijective", None)
    return out, None


def invert_perm(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return inv


# ---------------------------------------------------------------------
# The dihedral construction (D12, order 24)
# ---------------------------------------------------------------------
C3 = SP((1, 2, 0, 3, 4, 5, 6, 7), (1,) * 8)  # 3-cycle on coords 0-2


def _quarter(a, b):
    perm = list(range(8))
    sign = [1] * 8
    perm[a], perm[b] = b, a
    sign[a] = -1  # y_a = -x_b, y_b = x_a
    return SP(perm, sign)


Q1 = _quarter(3, 4)
Q2 = _quarter(5, 6)

G = compose(C3, compose(Q1, Q2))            # order 12, even sign parity
G_BAD = compose(C3, Q1)                     # order 12, ODD sign parity
R = SP((1, 0, 2, 4, 3, 6, 5, 7), (1,) * 8)  # inverting reflection

ELEMENTS = [power(G, k) for k in range(12)]
ELEMENTS += [compose(R, e) for e in list(ELEMENTS)]
_INDUCED = [induced_perm(e) for e in ELEMENTS]
PERMS = [p for p, _w in _INDUCED]  # None entries if validation fails;
# the checks stage reports that properly instead of crashing at import.
PINV = [invert_perm(p) if p is not None else None
        for p in PERMS[:12]]  # inverses for g^k, k = 0..11


def group_checks():
    """Veldora's five executable checks + the adversarial control."""
    order = None
    acc = IDENT
    for k in range(1, 25):
        acc = compose(G, acc)
        if acc == IDENT:
            order = k
            break
    bad_perm, witness = induced_perm(G_BAD)
    checks = {
        "g_order_exactly_12": order == 12,
        "g_order_observed": order,
        "r_squared_is_identity": compose(R, R) == IDENT,
        "r_conjugates_g_to_inverse":
            compose(R, compose(G, R)) == inverse(G),
        "exactly_24_distinct_elements": len(set(ELEMENTS)) == 24,
        "every_element_permutes_all_240_roots":
            all(induced_perm(e)[0] is not None for e in ELEMENTS),
        "generator_sign_parity_even": G.sign.count(-1) % 2 == 0,
        "adversarial_single_quarter_turn_rejected": bad_perm is None,
        "adversarial_sign_parity_odd": G_BAD.sign.count(-1) % 2 == 1,
        "adversarial_witness_root": witness[0] if witness else None,
        "adversarial_witness_image": witness[1] if witness else None,
    }
    checks["all_pass"] = all(v for k, v in checks.items()
                             if isinstance(v, bool))
    return checks


# ---------------------------------------------------------------------
# Schedules at depth 3 (digits are root indices 0..239)
# ---------------------------------------------------------------------
def coupled_map(a):
    """Prefix-coupled schedule: b0 = a0, b1 = pi_{a0}(a1),
    b2 = pi_{a1}(a2), with pi_d the root permutation of g^(d mod 12)."""
    a0, a1, a2 = a
    return (a0, PERMS[a0 % 12][a1], PERMS[a1 % 12][a2])


def coupled_inverse(b):
    """Sequential recovery (Veldora's bijection argument)."""
    b0, b1, b2 = b
    a0 = b0
    a1 = PINV[a0 % 12][b1]
    a2 = PINV[a1 % 12][b2]
    return (a0, a1, a2)


IND_PERMS = [PERMS[0], PERMS[1], PERMS[2]]  # levels use I, g, g^2
IND_PINV = [invert_perm(p) for p in IND_PERMS]


def independent_map(a):
    return tuple(IND_PERMS[j][a[j]] for j in range(3))


def independent_inverse(b):
    return tuple(IND_PINV[j][b[j]] for j in range(3))


# ---------------------------------------------------------------------
# Exact points in Q(sqrt(5)): sqrt(8) * point = alpha + beta * LAM,
# alpha, beta integer vectors (LAM^2 = 3*LAM - 1).
# ---------------------------------------------------------------------
def exact_fixed(digits):
    r0, r1, r2 = (ROOTS[d] for d in digits)
    alpha = tuple(r0[k] - r2[k] for k in range(8))
    beta = tuple(r1[k] + 3 * r2[k] for k in range(8))
    return alpha, beta


def exact_coupled(a):
    return exact_fixed(coupled_map(a))


def exact_independent(a):
    return exact_fixed(independent_map(a))


def float_point(alpha, beta):
    return tuple((alpha[k] + beta[k] * LAM) / math.sqrt(8)
                 for k in range(8))


# ---------------------------------------------------------------------
# Verification stages
# ---------------------------------------------------------------------
def verify_sampled(depth3_samples=200_000, seed=20261130):
    rng = random.Random(seed)
    bad2 = 0
    for a0 in range(NROOTS):
        p0, p0i = PERMS[a0 % 12], PINV[a0 % 12]
        for a1 in range(NROOTS):
            if p0i[p0[a1]] != a1:
                bad2 += 1
    bad3 = 0
    for _ in range(depth3_samples):
        a = tuple(rng.randrange(NROOTS) for _ in range(3))
        if coupled_inverse(coupled_map(a)) != a:
            bad3 += 1
        if independent_inverse(independent_map(a)) != a:
            bad3 += 1
    return {"depth2_coupled_failures": bad2,
            "depth3_sampled_failures": bad3,
            "depth3_samples": depth3_samples, "seed": seed}


def verify_exhaustive():
    """Stream all 240^3 = 13,824,000 addresses; recover each digit
    sequentially and compare. Nothing is materialized."""
    total = 0
    bad = 0
    t0 = time.time()
    for a0 in range(NROOTS):
        p0 = PERMS[a0 % 12]
        p0i = PINV[a0 % 12]
        for a1 in range(NROOTS):
            if p0i[p0[a1]] != a1:
                bad += 1
            p1 = PERMS[a1 % 12]
            p1i = PINV[a1 % 12]
            for a2 in range(NROOTS):
                if p1i[p1[a2]] != a2:
                    bad += 1
                total += 1
        if a0 % 40 == 0:
            print(f"  ... a0={a0} total={total} bad={bad} "
                  f"elapsed={time.time() - t0:.1f}s", flush=True)
    return {"addresses_checked": total, "failures": bad,
            "expected_total": NROOTS ** 3,
            "seconds": round(time.time() - t0, 2)}


# ---------------------------------------------------------------------
# Exact census: min |A + LAM*B| / sqrt(8) over difference triples,
# compared in exact integer arithmetic. |A + LAM*B|^2 = (P + LAM*Q)
# with P = |A|^2 - |B|^2, Q = 2 A.B + 3|B|^2; and P + LAM*Q equals
# (U - V sqrt(5)) / 2 with U = 2P + 3Q, V = Q. Squared distance is
# (U - V sqrt(5)) / 16.
# ---------------------------------------------------------------------
def _sign_u_minus_vsqrt5(u, v):
    if v == 0:
        return (u > 0) - (u < 0)
    if u == 0:
        return -((v > 0) - (v < 0))
    if v > 0:
        if u < 0:
            return -1
        c = u * u - 5 * v * v
        return (c > 0) - (c < 0)
    if u > 0:
        return 1
    c = 5 * v * v - u * u
    return (c > 0) - (c < 0)


def _cmp_dist2(c1, c2):
    """Compare squared distances given as (U, V) meaning (U - V sqrt5)/16."""
    return _sign_u_minus_vsqrt5(c1[0] - c2[0], c1[1] - c2[1])


def _dist2_uv(A, B):
    a2 = sum(x * x for x in A)
    b2 = sum(x * x for x in B)
    ab = sum(x * y for x, y in zip(A, B))
    P = a2 - b2
    Q = 2 * ab + 3 * b2
    return (2 * P + 3 * Q, Q)


def census():
    import numpy as np
    from scipy.spatial import cKDTree

    diffs = sorted({tuple(r[k] - s[k] for k in range(8))
                    for r in ROOTS for s in ROOTS})
    zidx = diffs.index((0,) * 8)  # the zero difference
    D = np.array(diffs, dtype=np.float64)
    radius = 0.17  # above sqrt(8) * baseline = 0.15765..., margin kept
    candidates = []  # (d0_idx, d1_idx, d2_idx) difference triples

    # Case first-difference at level 0: d0 != 0 required (the case IS
    # "addresses differ at level 0"); A = d0 - d2, B = d1 + 3 d2,
    # independent given d2. NN search per d2.
    for i2, d2 in enumerate(diffs):
        X = D - np.array(d2, dtype=np.float64)        # A candidates
        Y = D + 3.0 * np.array(d2, dtype=np.float64)  # B values
        tree = cKDTree(X)
        hits = tree.query_ball_point(-LAM * Y, r=radius)
        for i1, js in enumerate(hits):
            for i0 in js:
                if i0 != zidx:
                    candidates.append((i0, i1, i2))
    case0 = list(candidates)

    # Case first-difference at level 1: d0 = 0 and d1 != 0 required;
    # A = -d2, B = d1 + 3 d2.
    case1 = []
    for i2, d2 in enumerate(diffs):
        Y = D + 3.0 * np.array(d2, dtype=np.float64)
        vals = np.linalg.norm(-np.array(d2, dtype=np.float64) + LAM * Y,
                              axis=1)
        for i1 in np.nonzero(vals < radius)[0]:
            if int(i1) != zidx:
                case1.append((None, int(i1), i2))

    def exact_eval(triples, case):
        best = None
        best_witness = None
        count = 0
        for t in triples:
            if case == 0:
                if t[0] == zidx:
                    continue  # not a level-0 first difference
                d0, d1, d2 = (diffs[t[0]], diffs[t[1]], diffs[t[2]])
                A = tuple(d0[k] - d2[k] for k in range(8))
            else:
                if t[1] == zidx:
                    continue  # not a level-1 first difference
                d1, d2 = diffs[t[1]], diffs[t[2]]
                A = tuple(-d2[k] for k in range(8))
            B = tuple(d1[k] + 3 * d2[k] for k in range(8))
            uv = _dist2_uv(A, B)
            if best is None or _cmp_dist2(uv, best) < 0:
                best, best_witness, count = uv, (A, B, t), 1
            elif _cmp_dist2(uv, best) == 0:
                count += 1
        return best, best_witness, count

    best0, wit0, cnt0 = exact_eval(case0, 0)
    best1, wit1, cnt1 = exact_eval(case1, 1)
    # Case first-difference at level 2: |LAM^2 * d| / sqrt(8), min at
    # the shortest difference |d| = sqrt(8): value LAM^2 exactly.
    lam2 = LAM * LAM
    results = {}
    for name, best, cnt in (("level0", best0, cnt0), ("level1", best1, cnt1)):
        if best is not None:
            val = math.sqrt(max((best[0] - best[1] * math.sqrt(5)) / 16, 0.0))
            results[name] = {"min_separation": val, "exact_U_V": best,
                             "achieving_difference_pairs": cnt}
    results["level2"] = {"min_separation": lam2}
    global_best = min(results, key=lambda k: results[k]["min_separation"])
    gmin = results[global_best]["min_separation"]
    return {"differences": len(diffs),
            "candidate_triples_level0": len(case0),
            "candidate_pairs_level1": len(case1),
            "cases": results,
            "global_min_case": global_best,
            "global_min_separation": gmin,
            "filed_baseline": BASELINE_MIN_SEP,
            "matches_baseline": abs(gmin - BASELINE_MIN_SEP) < 1e-12,
            "witness_AB_level0": wit0, "witness_AB_level1": wit1}


STAGES = ("checks", "verify", "verify-exhaustive", "census")

if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "checks"
    if stage not in STAGES:
        print(f"unknown stage word {stage!r}; expected one of {STAGES}")
        raise SystemExit(2)
    if stage == "checks":
        out = group_checks()
    elif stage == "verify":
        out = verify_sampled()
    elif stage == "verify-exhaustive":
        out = verify_exhaustive()
    else:
        out = census()
    print(json.dumps(out, indent=2, default=str))
