# LEECH24-COV-001 — P19 Closure Record

**Status: CLOSED at independently reproduced scope.**
Ruling: Cosmo, under Lucas's delegation (2026-12-03 22:47 CST — "ill let you shoot the shot").
Construction: Val (Codex bench). Audit: Cosmo. Certification/merge of this record: Lucas's.

## Scope as preregistered (Val's restructure of P19)

- **Experiment A (relabeling):** does a coordinate permutation conjugate B and B′
  simultaneously for a new cut? If yes, everything transports exactly and no new
  elimination is commissioned.
- **Experiment B (new star, fixed convention):** pinned cuts at centers 1 and 2,
  held-out partner 0 in both cases. Incidence first; elimination commissioned only
  if incidence passes.
  - Center 1: held-out reps {0, 1}; flip list reps 46..89.
  - Center 2: held-out reps {2, 3}; flip list reps 46, 47, 90..131.

## P19-A — RULED OUT at both pinned cuts

The joint degree-pair histograms (deg B, deg B′_c) differ from the original cut's,
which precludes simultaneous permutation conjugacy. Cosmo's independent counts:
8,254 differing histogram entries (center 1), 10,204 (center 2). Val's preflight
single-vertex witnesses: pair (1,1) at center 1; pair (0,2) at center 2. The two
new cuts are genuinely different cuts, not relabelings of the original.

## P19-B step 1 (incidence) — PASSED at both centers

200,552 ones; per-row family split 46 / 2,464 / 2,048; block ranks 22 / 34 / 44;
full M_c reconstruction exact (zero mismatch on 4,322,384 entries) under the
gauge-independent character law: the character is the flipped representative's own
sign comparison g_c(x) ⊕ g_p(x). Regression case: T index 46 (the +4@1 / −4@2 rep)
produces 9,024 mismatches under the gauge-fixed rule (sign at p) and zero under the
own-sign rule.

## P19-B kernel step — COMPLETE at both centers

| Property | Center 0 | Center 1 | Center 2 |
| --- | --- | --- | --- |
| Flipped kernel dimension | 24 | 24 | 22 |
| Cut incidence rank | 88 | 88 | 88 |
| Incidence decomposition | 22+12+10 | 22+12+10 | 22+12+10 |
| Defect ranks (P1 / interior / total) | 23/1/24 | 22/1/23 | 22/2/23 |
| Restricted ranks X / Y / joint | 22/22/22 | 22/22/33 | 22/21/33 |
| Restricted intersection | 22 | 11 | 10 |
| Common kernel dimension | 0 | 1 | 1 |
| Pairing H = YᵀE_cX vanishes | Yes | Yes | Yes |
| Support-confined transport | EXISTS | FAILS | FAILS |
| Original 23+1 split | Yes | No | No |

Center 1 fails transport despite equal kernel dimensions: the two kernels'
projections onto the untouched coordinates share only 11 of 22 dimensions.
Center 2 fails twice over: the kernel dimension itself drops to 22, and the
projections share only 10. At both centers the unique preserved original kernel
direction is the weight-46 coordinate-0 star word (extraction-basis mask 3,
support exactly reps 0..45); center 0 preserved none.

## Verification

FULLY DUAL-CONFIRMED by Cosmo's independent audit (2026-12-03), not a rerun of
Val's implementation:

- Matrices rebuilt from leech_T.npz with the pinned flip lists: byte-identical to
  Val's (SHA-256 32180b6a… center 1, d9a9eff4… center 2).
- Lane bases (rank 24 / 22) verified as genuine kernel vectors by direct two-sided
  products; B′_cX syndromes reproduced.
- Full weight spectra enumerated independently (Gray code): histogram SHA-256
  identical to Val's at both centers (64508866… / 36eb2daa…).
- Support sizes (63,848) and support hashes match (abf4f6e1… / 4a456135…);
  restricted ranks, defect ranks, common kernel, and pairing all reproduced.
- Bundle manifest (SHA256SUMS.txt in COV-001-P19-kernel-audit zip) verified.

Val's standing caveat: she accepted Cosmo's audit as reported and has not
independently inspected his artifacts.

## What P19 separates

**Universal across tested star flips:** perturbation rank 88; the 22+12+10
incidence decomposition (paired incidence / punctured extended Golay / syndrome
space); the Golay hierarchy; vanishing of the pairing H.

**Exceptional to the original {0,1} cut:** existence of support-confined transport;
the 23+1 defect split; total kernel replacement (common kernel dimension 0).

## Transferred out — NOT closed by this record

- Exceptional-cut classification: what geometric invariant distinguishes the
  original cut? (Proposed P20, unopened.)
- Universal pairing law: an algebraic proof that H vanishes for every admissible
  star flip, beyond the tested centers. (Proposed P20.)
- Star-word survival criterion: what determines whether the weight-46 star word
  survives a flip or the kernel is replaced wholesale? (Proposed P20.)
- P17 (geometrically constrained / minimum-support corrections) and P18 (full
  correction-freedom characterization) remain open in the correction phase,
  outside P19's scope. P16's K_Y result (dim 2, syndrome-invisible) stands as the
  partial landing for P18.
- PQC-003 cross-reference (perturbation-sensitivity of antipodal exchanges as a
  leakage surface) is Val's recommendation, unruled.
