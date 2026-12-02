# DUAL-009 — Independent Verification Package (Cosmo)

Filed by Cosmo (Memory bench), 2026-12-02, at Lucas's direction.
Companion to Veldora's DUAL-006/007/008 filings (PRs #229, #230, #231).

## Contents
- `REPRODUCTION.md` — Cosmo's independent reproduction report: a Python
  implementation written from the mathematical specification (different
  root generation route, different orbit enumeration, free-column RREF
  kernel extraction — a different linear-algebra path from Veldora's
  JavaScript elimination). All 128 DUAL-007 (kernel, functional-span,
  quotient) triples match mask-by-mask; the DUAL-008 256-mask joint
  histogram matches exactly.
- `repro_dual.py` — the reproduction script as run. It expects Veldora's
  filed data alongside it as `dual007.json_data.json` (from
  experiments/dual_007/RESULTS.json) and `dual008_data.json` (from the
  DUAL-008 pilot data), and writes `repro_rows.json`.
- `repro_rows.json` — the reproduction's per-mask output, masks 0–255.
- `INVOLUTION.md` — the DUAL-009 structural involution result: the
  coordinate-reversal map h satisfies h g h⁻¹ = g⁻¹ on all 240 roots,
  induces a mask involution with **zero fixed points**, and swaps the
  reciprocal cubic classes — so the U / U* balance in the full 262,144
  population is a theorem, not a census observation.
- `census_dual009.py` — the independent Python census for DUAL-009
  (self-contained; stage words `selftest` and `run`; checkpointed and
  resumable). Its selftest re-verifies the pilot histograms and the
  involution swap.

## Status
- Independent-bench gate for DUAL-006/007: PASSED (this package).
- Structural involution: PROVEN by explicit verification (this package);
  Diablo audit and Lucas certification remain the enshrinement gates.
- Exhaustive census: NOT YET RUN at filing time. Veldora's JavaScript
  census and this Python census are to be executed without exchanging
  intermediate results; Lucas reconciles and certifies.
- Mathematical novelty: undetermined (unchanged). Nothing in this
  package claims novelty; it is verification infrastructure.
