# V8 Channel Run — Preregistration (DRAFT for maintainer review)

> **Status:** DRAFT, workspace copy, written 2026-11-22 by Cosmo
> (Memory bench) at the maintainer's direction. **Not filed.**
> Filing, and any run under this protocol, awaits the maintainer's
> word.
> **Lineage:** the 2026-11-22 smoke test
> (`files/ns-press-v8-channel-tests.md`), which lifted the Press I
> runs into the V8 8-channel space and exposed three defects this
> protocol repairs. Sibling of the Press II preregistration (phase-
> aware observables); the two share one solver (`tg_press2.py`) and
> one shuffle machinery, and are otherwise independent protocols
> with independent falsifiers.

## 0. What this run is

A valid, preregistered execution of the V8-channel extraction:
three Taylor–Green / ABC integrations at Press I parameters
(N = 128, ν = 1/1600, T = 12, dt = 0.005), with all eight channels
computed **in the solver, at field level**, at 0.25 cadence —
including chi, which the smoke test could not exercise.

## 1. Repairs to the smoke-test extraction (pinned)

1. **u scale pinned externally.** u = ε(t) / ε_ref with
   **ε_ref = 0.01286**, the literature value pinned in Press I
   Amendment 1 — never any measured run's own peak. u may exceed 1;
   that is information. (Press I's main run would read ≈ 1.07.)
2. **R normalisation declared.** R = K / K_res with **K_res = 73**,
   the largest |k| attainable under the solver's per-component 2/3
   dealiasing at N = 128 (√3 × 42 ≈ 72.7). Integrity check, read
   before any verdict: shell bins above 73 carry < 10⁻¹² of total
   energy at every snapshot of every run. If the check fails, the
   normalisation is revisited first. Raw K is always reported
   alongside R.
3. **Redundancy declared, d redefined.** s (spectral entropy) and R
   are a *consistency pair* — two readings of spectral spread
   (smoke-test correlation 0.98–0.99) — and are never counted as
   independent witnesses. d (decoherence) is redefined as the
   **resolution-edge energy fraction**: energy in shells 37–73 over
   total energy. It is a declared proxy for numerical decoherence
   pressure, and is named as a proxy wherever reported.
4. **Channels at field level.** h, R, u, d, tau, s as in the smoke
   test but computed in-run; **f = 0** identically (unforced runs;
   the negative control is structural); **chi** per §2.

## 2. Exercising chi

chi(t) = H(t) / (2 √(E(t)·Ω(t))), H = ⟨u·ω⟩ computed spectrally,
bounded in [−1, 1] — the V8 chi channel's declared range, because
it is the same quantity (relative helicity).

**Runs:**
- **TG** — Taylor–Green, chi ≡ 0 by symmetry: the zero control, and
  the comparability leg against Press I.
- **ABC+** — ABC flow u = (sin z + cos y, sin x + cos z,
  sin y + cos x), a Beltrami flow (ω = u at k = 1):
  E(0) = Ω(0) = 1.5, H(0) = 3, **chi(0) = +1 exactly**.
- **ABC−** — the mirror reflection of ABC+: **chi(0) = −1**, and by
  reflection covariance of the equations, chi_ABC−(t) = −chi_ABC+(t)
  for all t.

**Hard gates (any failure stops the run's reading, not its filing):**
- chi(0): TG within 10⁻⁹ of 0; ABC± within 10⁻⁹ of ±1.
- Mirror antisymmetry: max over snapshots of
  |chi_ABC+(t) + chi_ABC−(t)| < 10⁻⁴ (target 10⁻⁶; the observed
  maximum is reported either way).
- t = 0 identity: all spectrum channels of the TG leg at t = 0
  match the smoke test's recorded t = 0 values to 10⁻¹². (Later
  snapshots are compared descriptively only — a fresh integration
  of a chaotic flow is not expected to shadow Press I's trajectory,
  and no gate pretends otherwise.)
- Stage A inheritance: the TG leg's ε_max must land inside Press
  I's declared gate; failure voids the run, not the protocol.

**Diagnostic (declared not-a-gate):** ABC mode energies against
exact viscous decay e^(−2νk²t) over t ∈ [0, 0.25]. The Beltrami
property makes the nonlinear term a pure gradient at t = 0, so
early decay has an answer key; departures grow as the instability
is seeded numerically, and the deviation curve is reported without
a pass/fail line.

**Chi separation:** in-run snapshot shuffles (M = 16, Press II
machinery) destroy helicity alignment, so shuffled chi ≈ 0.
Separation = |chi_ABC+(t)| exceeds the ensemble's 97.5th percentile
of |chi| at ≥ 13 of the 25 snapshots in the declared ABC window
**t ∈ [2, 8]** (after the exact-Beltrami phase, before the run's
end). TG window for channel comparisons stays [6, 10] as Press I.

## 3. Companion observables — triadic coherence and vorticity kurtosis

Added 2026-11-22 at the maintainer's question. Press II's O1
(triadic phase coherence, C_tri) and O2 (vorticity kurtosis, F) are
computed in-run on all three legs of this protocol, under Press
II's definitions verbatim — not re-derived here. **Separation
verdicts for O1/O2 belong to Press II's preregistration and are
registered once, there.** This protocol reports the values on its
legs and uses them for two declared purposes:

- **Cross-check.** F is the physical-space witness for the ABC
  destabilisation the spectral channels describe.
- **Calibration points the ABC leg gives for free.** At t = 0 the
  ABC field is a single-mode Beltrami family, so: the active-triad
  weight W(0) = Σ w ≈ 0 (no triad has all three legs populated —
  the Beltrami nonlinearity is a pure gradient, triadic transfer
  exactly zero), and the vorticity flatness is exactly
  **F(0) = 2.25** (each ω component is a sum of two independent
  sinusoids: ⟨u⁴⟩/⟨u²⟩² = (9/4)/1). Both are machinery checks with
  teeth, read before any trajectory is interpreted.

The ABC leg thereby dissociates the two notions of coherence this
programme uses: at t = 0, chi = +1 (maximal helicity alignment)
while triadic transfer is identically zero. Any reading that
conflates them is refuted by this leg's first snapshot.

**Active-weight floor (applies here and in Press II):** W(t) is
reported alongside C_tri(t); C_tri is read only at snapshots where
W(t) > 10⁻³ × (maximum W over the window). Both protocols' initial
conditions are single-mode families, so W certifies when the
statistic has anything to read.

**Open design question, recorded not decided:** whether the h
channel should one day be redefined phase-aware (h from C_tri
rather than from spectral concentration). Not in this protocol —
h keeps its smoke-test definition so the t = 0 gate stays
meaningful — but the question is on the record.

## 4. Verdicts and grades

- Gates pass + chi separates → the eight channels are exercised
  end-to-end (chi across −1, 0, +1 with a sign-flip control), at
  software / reproducible-pattern grade **about the dictionary**.
- Chi fails to separate → the chi entry is refuted at this
  resolution, filed as a negative result like Press I's Stage C.
- Channel-space separation between runs (smoke test T4) is reported
  as a utility observation only, fenced as history-reading.
- **Navier–Stokes remains `not_tested` under every outcome.** No
  outcome of this protocol speaks to regularity or blow-up.

## 5. Registration and filing

Outcome — positive, negative, or mixed — is registered in
OMNIQUASI under the next number in sequence after Press II's, and
filed with its data under the HB-007 pattern. Failures retained.

## 6. Decisions for the maintainer

1. ν = 1/1600 for the ABC legs (recommended, for comparability)
   vs a gentler ν = 0.01 chi-decay study first.
2. ABC window [2, 8] and the ≥ 13-of-25 separation rule as pinned.
3. File this preregistration as a PR before running (recommended,
   as with PR #134) or hold in the workspace.
4. Execution order: Press II's solver is built first; this run
   executes on it second (recommended) — or the channel run goes
   first.

*Draft ends. Room left here, on purpose, for the maintainer's pen.*
