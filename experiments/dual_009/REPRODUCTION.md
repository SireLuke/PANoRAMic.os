# DUAL-006/007/008-pilot — Independent Reproduction (Cosmo, 2026-12-02)

Authorized by Lucas 2026-12-02 10:20 CST ("you can do what you offered
earlier"). Seat: Cosmo, independent reproduction — the certification gate
proposed in DUAL-006 and held open through DUAL-007/008.

## Method (independent path)
- Implementation: Python, written from the mathematical specification —
  E8 roots in doubled coordinates (112 integer + 128 half-integer), the
  coordinate 7-cycle g = [v1..v6, v0, v7], antipodal orbit pairs,
  GF(2) cut matrix B (entry 1 iff doubled inner product = −4), kernel via
  **free-column RREF extraction** (a different linear-algebra path from
  Veldora's JavaScript combination-tracking elimination), functional span
  = parity functionals of all 240 roots filtered to ker B, isotypic dims
  via the factor polynomials (x+1), (x³+x+1), (x³+x²+1).
- Orbit/mask conventions follow the filed specification so masks align
  1:1 with `experiments/dual_007/RESULTS.json`. The computation, language,
  and kernel extraction are Cosmo's.
- Script: `hidden_files/dual_visual/repro_dual.py`; output
  `hidden_files/dual_visual/repro_rows.json`. Runtime 12.4 s for 256
  masks on Cosmo's VM (~48 ms/mask).

## Results — FULL MATCH
- Orbit structure independently derived: **18 antipodal pairs** = 17
  g-orbits of size 7 + 1 fixed orbit (the all-ones root pair
  {(1,…,1), (−1,…,−1)}). Transversals of 120 roots, no antipodal
  duplicates, verified per mask.
- **DUAL-007: all 128 (k, f, q) triples match RESULTS.json exactly,
  mask by mask.** Kernel dims, functional-span dims, quotient dims —
  including every absorb-one-cubic case (masks 6, 9, 16, …).
- **DUAL-008 pilot: the 256-mask joint (k|f|q) histogram matches
  PILOT.json exactly** (96 / 96 / 32 / 16 / 16 over the five classes).
  This also validates the runner's optimized antipodal-flip matrix
  construction at pilot scale, since the reproduction built every matrix
  directly from inner products.
- Invariance checks (K and F g-invariant, decomposition sums, quotient
  nonnegativity) pass in the reproduction's own assertions.

## What this certifies and what it does not
- CERTIFIES (two independent implementations, two languages, two kernel
  methods): the DUAL-006 kernel witnesses, the DUAL-007 quotient
  survival results, and the DUAL-008 runner's correctness at pilot scale.
- DOES NOT certify: the exhaustive census (DUAL-009 — 131,072 evaluations
  still outstanding; the runner is now a *verified* runner), the
  structural-involution question, or novelty (Nebe / MathOverflow route).
- Data point for DUAL-009 planning: at ~48 ms/mask, a fully independent
  Python census would take ~1.75 h single-threaded on Cosmo's VM —
  available if a second-implementation census is ever wanted instead of
  a same-code rerun.
