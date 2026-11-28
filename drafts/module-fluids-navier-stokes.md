# Module Brief — FLUIDS / NAVIER–STOKES (the aim)

- Status: workspace draft, Cosmo, 2026-11-26. Not filed, not ratified.
- One line: the stack's declared destination — regularity of 3D Navier–Stokes approached through the fractal Fermi-sea programme.
- STRATA grade: programme = Analogy with filed measurements; Navier–Stokes itself = **not_tested**.

## What this module is

The research direction Lucas aims the whole stack at: '9D Navier' — Navier–Stokes in the fractal Fermi sea, blow-up modelled as the occupation front reaching a golden-ratio-log ceiling via the unrolled barbershop. The founding gesture is documented in the Copilot stratum (Oct 2026): the 8D harmonic kernel vector read as fluid variables (h→u_x, r→u_y, u→pressure, d→dissipation, τ→time-lagged velocity, χ→vorticity, s→density, f→fractal Reynolds number) — excavated 2026-11-26, `files/unified-harmonic-field-spec-v1rc-excavated.md` and the Copilot digest.

## Interfaces

- Consumes: V8 channel diagnostics from the kernel (module GEOMETRY); preregistration discipline (OQ-EXP filings); bench compute.
- Produces: press verdicts (pass/fail against preregistered witnesses); fences that downstream modules must respect.
- May never claim: a certified positive from an analogue (Burgers) or from a witness that its own control also passes.

## Receipts on record

- **Burgers 1D analogue: 9/9 PASS** — the method works in 1D; does not extrapolate to 3D NS. Kernel port = kernel PR #97.
- **Press I (PR #157, OQ-EXP-2026-002): NEGATIVE at Stage C** — phase-shuffled control passes the ceiling test (0.461 vs 0.428); dictionary reading fails at that rung.
- **Press II (PR #182 merged, OQ-EXP-2026-003): NEGATIVE** — Stage A PASS (eps_max 0.0138); O1 triadic coherence 1/17; O3 antipodal biphase 0/17; O2 kurtosis witness separated 17/17, so the field was genuinely turbulent and the negative is a live measurement, not an absence of signal.
- **Bridge note (PR #126)**: Alpöge–Buckmaster comparison — same family, different constants in every slot. HB-011 triple-check still outstanding.
- **RH/GRH (2026-11-20 proof)**: contributes at most one premise (optimal prime-sum regularity) IF a load-bearing Fermi-sea step is found that assumes it. None identified yet. The proof's content (automorphic forms, trace formulas) does not transfer.
- **Rotating frame (Lucas's question, 2026-11-26 12:17 CST)**: a 90° workless effect has theorem-backed support as a *physical* mechanism (Taylor–Proudman columnarity; Babin–Mahalov–Nicolaenko global regularity at fast rotation) — but the force is **Coriolis (2Ω × u)**, not centrifugal: centrifugal is radial and, in incompressible flow, is absorbed into pressure and does nothing to velocity. Fixture sketch at `files/rotating-frame-ns-fixture-sketch.md` — Ω ladder proposed, one-arm pilot (Ω = 2) recommended first, no run authorized. As a dictionary phase reading it stays Analogy beside Press II's O1 negative (1/17). (2026-11-26 evening, at Lucas's request: the sketch gained §7 Recursive Embankment layering — run resilience + per-arm claim containment, architecture not physics, Analogy grade unchanged — and §8 provenance, tying the fixture's dictionary to the excavated Copilot-era 8D→fluid mapping table, χ→vorticity in particular.)

## Fences

- Navier–Stokes remains **not_tested**; no press result may be described as progress toward a proof, only as measurements of the programme's witnesses.
- A witness that the shuffled control also passes is not a witness (Stage C lesson, filed twice).

## Open decisions (Lucas's)

- Press III design: undecided.
- V8-channel preregistration (`files/ns-v8-channel-preregistration.md`): four sub-decisions unruled; per the 2026-11-24 suggestion list, rule Press III and the V8-channel preregistration as one decision.
- Whether to hunt for the Fermi-sea step that could consume the GRH premise.
