#!/usr/bin/env python3
"""GOSSET-KERNEL-STACK-001: does the HB-014 six-span refine Cosmo's HB-013 4+1+3?

Self-contained re-derivation (own E8 roots, own GF(2) linear algebra). It only READS
hb014_kernel.py's published output (outputs/hb014_kernel.json) and, as a set-equality
check, the root list of ns_abom_claude.py. hb014_kernel.py itself is never imported
or run (it writes its output file on import).

Setting (both HB-013 and HB-014): lexicographic positive system P = the 120 roots whose
first nonzero (doubled) coordinate is positive. B[a,b] = [<a,b> = -1] over GF(2), a,b in P
(equivalently A(a,-b)). Roots are in doubled integer coordinates, real = value/2.

Named pieces, as defined in the two entries:
  F       : span of the mod-2 functionals f_l(b) = <l,b> mod 2 (l a root) that lie in ker B
            (Cosmo: 16 roots, 8 distinct functionals, 4-dim span).
  e_theta : indicator of the highest root theta = (2,2,0^6), the unique zero column of B.
  star    : indicator of the 14 roots e0 +- e_j (j = 1..7), i.e. first coordinate 2 and
            exactly one other nonzero coordinate.
  star13  : star with theta removed (weight 13).
Five = F + e_theta (Cosmo: joint rank 5). Six = Five + star (HB-014: joint rank 6).

Preregistered reading (fixed before the run, from the request):
  joint rank 6  -> six-span refines 4+1+3 (6 of 8 dims named, 2 remain)
  joint rank >=7 -> spans differ; report divergence; reconciliation reopens.
(Rank of a stack of vectors in ker B, which has dim 8, cannot exceed 8, and 7+ is
impossible if the named five sit inside the six; the rank is computed, not assumed.)
"""
import itertools, json, os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
HB = os.path.join(REPO, "experiments", "ns_abom_e8_leech_eqbit_002_claude")

# ---------- GF(2) linear algebra on Python ints (bit i = coordinate i) ----------
def pack(bits):
    x = 0
    for i, b in enumerate(bits):
        if b:
            x |= 1 << i
    return x

def weight(x): return bin(x).count("1")

def rank(vecs):
    piv = {}
    for x in vecs:
        while x:
            h = x.bit_length() - 1
            if h not in piv:
                piv[h] = x
                break
            x ^= piv[h]
    return len(piv)

def span_basis(vecs):
    piv = {}
    for x in vecs:
        while x:
            h = x.bit_length() - 1
            if h not in piv:
                piv[h] = x
                break
            x ^= piv[h]
    return list(piv.values())

def in_span(x, vecs):
    return rank(list(vecs) + [x]) == rank(list(vecs))

def apply(Brows, v):
    """B v over GF(2); Brows[i] is row i as an int. Returns int (bit i = (B v)_i)."""
    out = 0
    for i, r in enumerate(Brows):
        if weight(r & v) & 1:
            out |= 1 << i
    return out

def right_kernel(Brows, m):
    """Basis of {v : B v = 0}, by eliminating on the augmented rows [B | I] of B^T."""
    cols = [0] * m                       # column j of B as int
    for i, r in enumerate(Brows):
        for j in range(m):
            if (r >> j) & 1:
                cols[j] |= 1 << i
    # row-reduce the columns tracking combinations; zero combos give kernel vectors
    piv = {}; ker = []
    for j in range(m):
        x, comb = cols[j], 1 << j
        while x:
            h = x.bit_length() - 1
            if h not in piv:
                piv[h] = (x, comb)
                break
            px, pc = piv[h]
            x ^= px; comb ^= pc
        else:
            ker.append(comb)
    return ker

# ---------- E8 and the lex cut matrix ----------
def e8_roots():
    roots = []
    for i, j in itertools.combinations(range(8), 2):
        for si, sj in itertools.product((2, -2), repeat=2):
            v = [0] * 8; v[i], v[j] = si, sj; roots.append(tuple(v))
    for s in itertools.product((1, -1), repeat=8):
        if sum(1 for x in s if x < 0) % 2 == 0:
            roots.append(tuple(s))
    return sorted(roots)

def dot4(u, v): return sum(a * b for a, b in zip(u, v))   # 4 x real inner product

def build():
    roots = e8_roots()
    assert len(roots) == 240 and len(set(roots)) == 240
    assert all(dot4(r, r) == 8 for r in roots)             # real norm^2 = 2
    P = [r for r in roots if next(x for x in r if x) > 0]
    assert len(P) == 120
    m = 120
    Brows = [pack([dot4(a, b) == -4 for b in P]) for a in P]   # [<a,b> = -1]
    assert all(Brows[i] >> j & 1 == Brows[j] >> i & 1 for i in range(m) for j in range(m)), "B not symmetric"
    return roots, P, Brows

def run():
    roots, P, Brows = build(); m = 120
    idx = {r: i for i, r in enumerate(P)}
    res = {"id": "GOSSET-KERNEL-STACK-001", "status": "EXPLORATORY_POST_HOC"}
    checks = {}

    # --- convention anchors against what is published ---
    sys.path.insert(0, HB)
    import ns_abom_claude as A                                      # read-only helper import
    checks["root set equals ns_abom_claude.e8_roots_doubled() (set and order)"] = (roots == list(map(tuple, A.e8_roots_doubled())))
    ker = right_kernel(Brows, m)
    checks["B symmetric, rank 112, kernel dim 8"] = (len(ker) == 8 and rank(Brows) == 112)
    assert all(apply(Brows, k) == 0 for k in ker)
    zc = [list(P[j]) for j in range(m) if not any(Brows[i] >> j & 1 for i in range(m))]
    checks["unique zero column is theta = (2,2,0^6)"] = (zc == [[2, 2, 0, 0, 0, 0, 0, 0]])

    # --- the five: functional piece F + e_theta ---
    func = lambda l: pack([(dot4(l, b) // 4) % 2 for b in P])
    inK = [l for l in roots if func(l) and apply(Brows, func(l)) == 0]
    distinct = sorted({func(l) for l in inK})
    F = span_basis(distinct)
    e_theta = 1 << idx[(2, 2, 0, 0, 0, 0, 0, 0)]
    Five = F + [e_theta]
    checks["16 roots with functional in ker B (Cosmo)"] = (len(inK) == 16)
    checks["8 distinct functionals, in +- pairs (Cosmo)"] = (len(distinct) == 8 and len({func(l) for l in inK if tuple(-x for x in l) in set(inK)}) == 8)
    checks["functional span rank 4 (Cosmo)"] = (len(F) == 4 and rank(distinct) == 4)
    checks["e_theta in ker B"] = (apply(Brows, e_theta) == 0)
    checks["F + e_theta joint rank 5 (Cosmo)"] = (rank(Five) == 5)
    integral = [l for l in inK if all(abs(x) in (0, 2) for x in l)]
    pairs = sorted({tuple(i for i, x in enumerate(l) if x) for l in integral})
    res["integral_roots_among_the_16_coordinate_pairs"] = [list(p) for p in pairs]
    checks["integral coordinate pairs = (0,7),(1,2),(3,4),(5,6) (Cosmo)"] = (pairs == [(0, 7), (1, 2), (3, 4), (5, 6)])

    # --- the six: add the star ---
    star = pack([r[0] == 2 and sum(1 for x in r[1:] if x) == 1 for r in P])
    star13 = star ^ e_theta
    checks["star weight 14 and in ker B"] = (weight(star) == 14 and apply(Brows, star) == 0)
    checks["star13 weight 13 and in ker B"] = (weight(star13) == 13 and apply(Brows, star13) == 0)
    checks["star and star13 differ exactly by e_theta"] = (star ^ star13 == e_theta)
    checks["star = the 7 pairs summing to 2e0 (roots e0+-e_j)"] = (
        sorted(P[i] for i in range(m) if star >> i & 1) ==
        sorted(tuple(2 if k == 0 else (s * 2 if k == j else 0) for k in range(8)) for j in range(1, 8) for s in (1, -1)))
    r5, r6 = rank(Five), rank(Five + [star])
    r6b = rank(Five + [star13])
    res.update(rank_five=r5, rank_five_plus_star=r6, rank_five_plus_star13=r6b,
               rank_functionals_plus_star=rank(F + [star]), kernel_dim=len(ker))
    checks["joint rank(five + star) = 6"] = (r6 == 6)
    checks["joint rank(five + star13) = 6 and same span as with star"] = (
        r6b == 6 and rank(Five + [star, star13]) == 6)
    checks["five subset of six (by construction, verified) and six subset of ker B"] = (
        all(in_span(v, Five + [star]) for v in Five) and all(apply(Brows, v) == 0 for v in Five + [star]))
    checks["all eight kernel dims accounted: ker/six has dim 2"] = (len(ker) - r6 == 2 and rank(ker + Five + [star]) == 8)
    # star is a NEW class of ker/Five-span, i.e. one of Cosmo's 'unnamed 3'
    checks["star not in span(five): its class in ker/five is nonzero"] = (not in_span(star, Five))
    # which of the leftover 3 is it? no canonical split exists; report the quotient sizes
    res["quotient_dims"] = {"ker_over_five": len(ker) - r5, "ker_over_six": len(ker) - r6}

    # --- weight spectra of the spans (informational) ---
    def spectrum(basis):
        from collections import Counter
        c = Counter()
        for coef in itertools.product((0, 1), repeat=len(basis)):
            if any(coef):
                v = 0
                for a, b in zip(coef, basis):
                    if a: v ^= b
                c[weight(v)] += 1
        return dict(sorted(c.items()))
    res["weight_spectrum_five_span"] = spectrum(span_basis(Five))
    res["weight_spectrum_six_span"] = spectrum(span_basis(Five + [star]))
    full = spectrum(span_basis(ker))
    res["kernel_weight_spectrum_matches_hb014_json"] = None

    # --- cross-check against hb014's published output (read-only) ---
    j = json.load(open(os.path.join(HB, "outputs", "hb014_kernel.json")))["lex"]
    res["kernel_weight_spectrum_matches_hb014_json"] = (
        {str(k): v for k, v in full.items()} == {str(k): v for k, v in j["kernel_weight_spectrum"].items()})
    for name, mine, theirs in [
            ("kernel_dim", len(ker), j["kernel_dim"]), ("rank", rank(Brows), j["rank"]),
            ("roots_with_mod2_functional_in_kernel", len(inK), j["roots_with_mod2_functional_in_kernel"]),
            ("rank_of_functionals", len(F), j["rank_of_functionals"]),
            ("rank_functionals_plus_e_theta", r5, j["rank_functionals_plus_e_theta"]),
            ("rank_functionals_plus_e_theta_plus_star", r6, j["rank_functionals_plus_e_theta_plus_star"]),
            ("star_weight", weight(star), j["star_weight"]),
            ("zero_columns", zc, j["zero_columns"])]:
        checks[f"matches hb014_kernel.json: {name}"] = (mine == theirs)
    checks["matches hb014_kernel.json: kernel weight spectrum"] = res["kernel_weight_spectrum_matches_hb014_json"]

    # --- negative controls: the checks must be able to fail ---
    rng_vec = pack([(i * 37 + 11) % 5 == 0 for i in range(m)])
    ctrl = {
        "one flipped bit of star leaves ker B": apply(Brows, star ^ (1 << 5)) != 0,
        "arbitrary vector is not in ker B": apply(Brows, rng_vec) != 0,
        "a combination of the five adds no rank": rank(Five + [Five[0] ^ Five[4]]) == 5,
        "e_theta + star13 recovers star (no hidden rank)": rank(Five + [star ^ star13]) == 5,
        "all 8 kernel dims are reached by ker itself": rank(ker) == 8,
    }
    res["negative_controls"] = ctrl
    # --- convention export: every named vector as a SORTED LIST OF ROOTS (order-independent),
    # so another bench can compare against its own files without agreeing on coordinate order.
    supp = lambda v: [list(P[i]) for i in range(m) if v >> i & 1]
    dig = lambda v: hashlib.sha256(json.dumps(supp(v)).encode()).hexdigest()[:16]
    res["named_vectors_as_root_sets"] = {
        "functionals_in_kerB_8_distinct": [{"support_size": weight(f), "sha256_16": dig(f), "roots": supp(f)} for f in distinct],
        "functional_span_basis_4": [{"support_size": weight(f), "sha256_16": dig(f)} for f in F],
        "e_theta": {"support_size": 1, "roots": supp(e_theta)},
        "star_14": {"support_size": weight(star), "sha256_16": dig(star), "roots": supp(star)},
        "star13": {"support_size": weight(star13), "sha256_16": dig(star13), "roots": supp(star13)},
    }
    res["checks"] = checks
    res["all_checks_pass"] = all(checks.values()) and all(ctrl.values())
    res["verdict"] = ("RANK_6_REFINES_4+1+3" if r6 == 6 and res["all_checks_pass"]
                      else "RANK_GE_7_OR_CHECK_FAILED" if r6 >= 7 else "CHECK_FAILED")
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    return res

if __name__ == "__main__":
    res = run()
    out = os.path.join(HERE, "outputs"); os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, "gosset_kernel_stack_check.json"), "w"), indent=1, sort_keys=True)
    for k, v in res["checks"].items():
        print(("PASS " if v else "FAIL ") + k)
    for k, v in res["negative_controls"].items():
        print(("PASS " if v else "FAIL ") + "control: " + k)
    print({k: res[k] for k in ("rank_five", "rank_five_plus_star", "rank_five_plus_star13",
                               "rank_functionals_plus_star", "quotient_dims", "verdict")})
    sys.exit(0 if res["all_checks_pass"] else 1)
