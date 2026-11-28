# Module Brief — MOONSHINE / VOA ALGEBRA

- Status: workspace draft, Cosmo, 2026-11-26. Not filed, not ratified.
- One line: the Monster vertex-operator-algebra line — seed propagation, floor censuses, and the constructive Griess algebra chain.
- STRATA grade: filed components at Reproducible domain pattern; the full Griess algebra and Monster action remain open as filed.

## What this module is

The algebraic wing that grew out of the Leech work: the moonshine module V♮, its floor dimensions generated (never stored) from the j-function, seed propagation across lattice shells, and Veldora's step-by-step constructive certification of the Griess algebra's weight-two space.

## Interfaces

- Consumes: Leech shell structure and association-scheme data (module GEOMETRY); exact integer arithmetic; the seed-propagation spec's halt/pause and base-neutrality rules.
- Produces: certificates (basis indices with SHA-256 digests, Gram matrices, invariance checks) that other modules may cite at exactly their filed scope.
- May never claim: a certificate for a sector beyond the one checked (momentum fixtures ≠ twisted sector ≠ full algebra).

## Receipts on record

- **Monster VOA floor census (PR #197, merged)**: floor dimensions generated from J coefficients through floor 5 (1, 0, 196884, 21493760, 864299970, 20245856256); the bench draft's decomposition corrected on filing (orbifold folds 196,560 → 98,280 pairs; twisted sector = 24 × 4,096 = 98,304). Doctrine: don't store floors, generate them.
- **Griess chain (Veldora, all merged)**: spec #176 → G0 basis certificate #178 → G1a Heisenberg blocks #180 → opposite-pair self-product #183 → cocycle #184 → G1c #185 → invariant bilinear form #188 → Gram certificate (G1e) #189 → exhaustive oscillator invariance (G1f) #190 → momentum star #191 → mixed star #193. Verified arithmetic: weight-two split **98,580 + 98,304 = 196,884**; untwisted = 98,280 momentum + 300 oscillator.
- **PROP-VOA-001 rev. 3 formal run (Cosmo, 2026-11-24, Lucas-authorized)**: ALL CLAIMS PASS on attempt 2 (attempt 1 failed on Cosmo's canonicalization bug; preserved). 50 transition edges audited, 0 violations, 0 orphans, exactly 6 seed records; canonical table 4,138 bytes ≈ 4.89×10⁶ states/byte at floor 5. **Run is UNFILED** — filing is Lucas's separate decision; not yet certified/adopted.
- **External check (Bhattacharjee preprint, graded 2026-11-25)**: refutes the Chester–Marrani "Leech algebra" and Dixon–Rosenfeld lines; explicitly does NOT touch the Griess algebra, the moonshine module, or this chain. Its Leech permutation-module decomposition (1+24+299+2576+17250+80730+95680) matches the house's filed seven-relation spectrum to the digit.

## Fences

- Still open as filed: momentum-sector triples beyond fixtures/stars, the twisted sector, the full Griess algebra, the Monster action. No certificate in the chain covers any of these.
- PR #199 (transition-edge audit implementation) body references a "#414 fix" — no such PR exists (404); the dangling reference is unresolved.

## Open decisions (Lucas's)

- File the PROP-VOA-001 rev. 3 run, or hold it passed-but-unfiled.
- Commons "soliton degree" definition via PROP-VOA machinery (from the 2026-11-24 suggestion list): unruled.
