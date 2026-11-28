# Spec DHN-LAT-001 — One-loop kink mass from lattice zero-point differences

Status: DRAFT (Cosmo, 2026-11-24, at Lucas's request). Not filed, not
run. Running it is Lucas's separate call.
STRATA position: benchmark fixture. The physics is textbook
(Dashen–Hasslacher–Neveu 1974); passing validates the house's
spectral machinery against a known result. It is not a measurement
of physical zero-point energy — it is a model computation in which
only a zero-point *difference* appears, as it must.

## Purpose

Compute the one-loop (zero-point) correction to a φ⁴ kink's mass on
a finite lattice, by DHN's prescription: diagonalize the
fluctuation operator around the kink and around the vacuum, and
take the mode-by-mode difference of zero-point energies,

    ΔM = (1/2) Σᵢ ( ωᵢ^kink − ωᵢ^vac ).

The lattice is the regulator: at fixed spacing the sum is finite,
and the kink/vacuum subtraction is taken at matched mode counting
(same N, same boundary-condition type), so no term is ever compared
against a different-sized spectrum.

## Model (units chosen so every check is a round number)

- 1+1D scalar, V(φ) = (λ/4)(φ² − 1)², with λ = 1/2, v = 1.
- Meson mass m² = V''(1) = 2λ = 1, so m = 1.
- Classical kink mass M_cl = (2√2/3)√λ = **2/3** exactly.
- Continuum fluctuation spectrum around the kink (Pöschl–Teller):
  one zero mode (ω² = 0, translation), one shape mode at
  **ω² = 3/4**, continuum from ω² = 1. These are the witnesses.
- Sites n = 1..N, spacing a, box L = Na.
  - Kink sector: φ₀ = −1, φ_{N+1} = +1 fixed; kink profile by
    numerical minimization of the discrete energy.
  - Vacuum sector: φ₀ = φ_{N+1} = +1 fixed; φ ≡ +1.
- Fluctuation operator (both sectors):
  H = (1/a²)·tridiag(−1, 2, −1) + diag( λ(3φₙ² − 1) ),
  eigenvalues ωᵢ². Dense symmetric eigensolve (numpy), N ≤ 3200.

## Runs (preregistered grid)

- Spacing scan at fixed L = 40: a ∈ {1, 1/2, 1/4, 1/8}
  (N ∈ {40, 80, 160, 320}).
- Box scan at fixed a = 1/4: L ∈ {20, 40, 80} (N ∈ {80, 160, 320}).
- One refinement point: a = 1/16, L = 40 (N = 640) if runtime allows.

## Claims (pass/fail fixed in advance)

- **C1 — zero mode.** The kink sector has exactly one eigenvalue
  ω₀² below 0.05 at every grid point; ω₀² decreases as L grows
  (boundary pinning lifts it; approach to 0 is the pass). The
  vacuum sector has no eigenvalue below 1 − 10⁻⁶.
- **C2 — shape mode.** The kink sector has exactly one further
  eigenvalue below the continuum threshold 1, and it converges to
  3/4 under refinement: |ω₁² − 3/4| smaller at each finer a in the
  spacing scan, and within 0.02 at a = 1/8.
- **C3 — classical mass.** The discrete kink energy M_cl^lat → 2/3
  under refinement: |M_cl^lat − 2/3| within 0.01 at a = 1/8, L = 40.
- **C4 — the DHN sum.** ΔM_lat(a, L) is negative at every grid
  point (preregistered sign: the one-loop correction lowers the
  kink mass), and its variation across the two finest spacings is
  smaller than across the two coarsest (convergence behaviour,
  reported as a table — the a → 0 limit of the bare sum is
  logarithmically divergent without the tadpole counterterm, and
  characterizing that drift is part of the deliverable, not a
  defect to hide).
- **C5 — controls.**
  (a) Antikink sector (+1 → −1 boundaries): ΔM identical to the
      kink's within eigensolver tolerance.
  (b) Displaced kink (minimization seeded off-centre): ΔM agrees
      with the centred kink within 1% at a = 1/4, L = 40
      (translation invariance of the answer, not of the profile).
  (c) Null: vacuum vs. vacuum under the two boundary conventions
      gives |ΔM| below 10⁻⁹ (matched counting sanity).

## Stage 2 (gated, not part of the pass/fail above)

Continuum matching: apply the standard 1+1D normal-ordering
(tadpole) subtraction and compare the extrapolated ΔM against the
literature DHN value for φ⁴. The reference value and its citation
must be pinned in the run report from the paper itself
(DHN 1974; Rebhan–van Nieuwenhuizen) before any comparison is
quoted — no continuum number is asserted in this spec.

## Outputs

- `dhn_lat_001_results.json`: per grid point — N, a, L, M_cl^lat,
  the five smallest kink-sector ω², the five smallest vacuum ω²,
  ΔM_lat.
- A short run report beside it, including any failed claim,
  unedited. Failures are filed, not tuned away.

## Fences

- A 1+1D toy scalar on a lattice. Nothing here measures nature's
  vacuum energy; the divergent absolute sum never appears.
- Passing reproduces known physics by an independent route
  (benchmark). It does not raise any PAN claim's STRATA rung by
  itself; the soliton/ZPE link it demonstrates belongs to QFT,
  and its bearing on USE/NAHT stays Analogy until separately
  argued.
