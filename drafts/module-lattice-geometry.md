# Module Brief — LATTICE GEOMETRY (the proven ground)

- Status: workspace draft, Cosmo, 2026-11-26. Not filed, not ratified.
- One line: the stack's evidence base — E8/Gosset and Leech lattice computations with exact, reproduced, dual-machine receipts.
- STRATA grade: multiple results at Reproducible domain pattern; the Leech rank is a corrected measurement (98,256 / 24, PR #208 filed) awaiting its second confirmation on Lucas's PC.

## What this module is

The cartography engine's hard core: the Gosset 4₂₁ polytope / E8 root system (240 roots, degree 56, shells [1, 56, 182, 1], diameter 3, NOT distance-regular), the flip eqbit on the Gosset graph state, and the climb to the Leech lattice (24D) via the 7-class association scheme. Kernel ambition (Lucas, 2026-11-23): this engine should graduate from engine to **runtime** for the rest of PANoRAMic.os — stated design intent, not_tested.

## Interfaces

- Consumes: exact integer / GF(2) computation; checkpointed long runs; the association-scheme spectrum (never materialize the global Leech adjacency — a dense matrix would be ~309 GB).
- Produces: certified numbers other modules may cite (cut ranks, spectra, transfer peaks); the antipodal ladder for Recursive Embankment; live portraits (every frame naming its projection and data source).
- Feeds: FLUIDS (channel geometry), MOONSHINE/VOA (Leech shell structure), Recursive Embankment fixtures.

## Receipts on record

- **Flip eqbit (PR #117)**: Gosset graph state is a genuine 240-qubit stabilizer state; antipodal cut entanglement = **112 ebits** (cut rank 112 of 120, nullity 8); antipodal transfer pretty-good, peak **0.882** (filed convention t≈42.34; Cosmo's plain-walk reproduction 0.8821 at t=26.78 — time-convention difference, recorded).
- **EQBIT-002**: 112 is extremal among balanced cuts only (n=10,000: balanced max 107, transversal min 114) — distributional, not a theorem. Involution search is D8-scoped, NOT full W(E8).
- **EQBIT-DRIFT-001**: dual-implemented (Cosmo + Diablo), filed PRs #177/#179/#181/#186/#192/#195; Leech antipodal transfer peak **0.999512** at ε=0 — an ideal noiseless model channel, not a wire.
- **Leech local-shell audit**: reproduced bit-exact on two machines (PR #194 record); suffix bug in #193 found and fixed by #203 — the math was never in doubt.
- **Leech global rank pilot (PR #166 preregistration)**: exact GF(2) rank of the 98,280×98,280 antipodal matrix B. Front half bit-matched on both machines (families 552 / 48,576 / 49,152; nonzeros 150,696,000; subrank 8,170, nullity 22). Lucas's PC run completed 2026-11-26 at 98,250 / 30 (PR #206, merged) — then superseded 2026-11-28: Veldora found the `eliminate()` bit-order bug, corrected rank **98,256 / nullity 24** (PR #208 filed, v2 script + correction note). Cosmo's VM lane stopped (accused v1 code). **Second confirmation still pending:** the fixed-mask rerun on Lucas's PC, prediction 98,256 / 24.
- **Cosmo composition bench (PR #159)**: six gates PASS, incl. independent enumeration of Leech's 196,560 minimal vectors via own Golay generation.

## Fences

- The Leech certificate validates Leech, not the eqbit. Transfer peaks are communication results, not error protection (no noise model, no decoder — see Recursive Embankment, Analogy).
- SU(8) is an atlas bookmark only; Door 1 (unitary channel mixing) ruled out (2026-11-23). Tau = temporal offset, not persistence (2026-11-21).

## Open decisions (Lucas's)

- The inverted (sign-flipped, +16) negative-Leech pilot: offered, word not yet given.
- Kernel-dimension reconciliation: Cosmo's 4+1+3 vs Claude's 6+2 partition of ker B — one short pass owed.
- Observatory build (live module portraits): offered, not started.
