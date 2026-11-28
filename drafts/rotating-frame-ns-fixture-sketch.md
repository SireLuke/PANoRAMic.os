# Rotating-frame Navier–Stokes fixture — SKETCH (not a preregistration)

- Status: workspace sketch, Cosmo, 2026-11-26. **Not preregistered, not filed, no run authorized.**
- Prompt: Lucas's question 2026-11-26 12:17 CST — does RH affect NS calculations (finite-linear / blow-up), and what would a 90° centrifugal effect do?
- Parent: `module-fluids-navier-stokes.md` (Fluids / NS module brief, same day). Successor-shape: Press II (`ns-press-ii-preregistration.md`, OQ-EXP-2026-003).

## 0. The one naming correction that decides what gets coded

Lucas's "90° centrifugal effect" is the right intuition under the wrong name — and the name matters, because the two forces do opposite things in code:

- **Coriolis, 2Ω × u — this is the 90° one.** Perpendicular to velocity by construction, so F·u = 0: it does no work, adds no energy, only redirects. This is the term that can break vorticity–strain alignment without feeding the fire.
- **Centrifugal, Ω × (Ω × r) — this one is radial, not 90°.** And in incompressible constant-density flow it is a pure gradient, −∇(½|Ω × r|²), so it is absorbed into a modified pressure and **does not affect the velocity field at all**. Coding a centrifugal term into an incompressible solver changes nothing except the pressure gauge.

So the fixture below implements **Coriolis**, not centrifugal. If the centrifugal wording survived into a spec, the run would measure zero by construction and look like a negative.

## 1. Why the idea has real teeth (as physics, not as dictionary)

- **Taylor–Proudman:** in the steady, inviscid, low-Rossby limit (Ro = U/(ΩL) ≪ 1), (Ω·∇)u = 0 — velocity uniform along the rotation axis, flow quasi-two-dimensional in the plane normal to Ω. 2D Navier–Stokes is globally regular (no blow-up). The theorem itself is a steady/inviscid limit, not a regularity proof for the viscous time-dependent problem — the 2D step is the bridge, stated as such.
- **Babin–Mahalov–Nicolaenko (BMN97 / BMN01; Chemin–Desjardins–Gallagher–Grenier 2006):** for the 3D rotating Navier–Stokes equations, global-in-time regular / mild solutions exist for arbitrarily large L² data provided the rotation speed Ω is fast enough — proven for periodic or stress-free domains, including resonant domains. Verified against the literature 2026-11-26 (Hieber–Monniaux survey summary of BMN97/BMN01/CDGG06; BMN global-regularity abstract for resonant domains).
- **Mechanism in one line:** blow-up is an alignment phenomenon — vortex stretching runs away when vorticity stays aligned with the strain field's extensional eigenvector. A workless perpendicular force is exactly the kind of thing that breaks alignment.

## 2. The counterweight (why the fixture scans Ω instead of assuming)

- Rotation can also **destabilize**: centrifugal instability in curved flow (Taylor–Couette) is real, and the rotation benefit is **non-monotonic in Rossby number** — e.g. Favier & Le Gal (C. R. Mécanique 2026) find the wake-transition threshold varies non-monotonically with rotation, with intermediate Ro *raising* the critical Reynolds number above the classical value.
- Consequence: no "more rotation = more regular" claim is preregistered. The Ω ladder is a scan, and a U-shaped response (benefit at fast Ω, harm or nothing at intermediate Ω) is a live outcome, not a failed run.

## 3. RH / GRH — one paragraph, same verdict as in chat

No effect on Navier–Stokes calculations or the blow-up question: regularity is vorticity/energy estimates (Sobolev, Littlewood–Paley, Beale–Kato–Majda), and no known NS strategy passes through ζ zeros. The single narrow door stays open: **if** a load-bearing Fermi-sea step sums over integer modes with multiplicative structure, GRH supplies optimal error terms for those sums as a certified premise. None identified yet; a finite-linear truncation over ordinary Fourier modes gives RH nothing to say. RH is therefore **not a variable in this fixture** — it is recorded here only so the question is not re-asked as if unanswered.

## 4. Fixture design (Press-shaped; values are proposals, not rulings)

- **Base:** Press II parameters exactly — Taylor–Green, N = 128, ν = 1/1600 (Re 1600), T = 12, dt = 0.005 — plus Coriolis term 2Ω × u with Ω = Ω ẑ. Same solver lineage (`tg_press2.py` + Coriolis term), same checkpoint discipline (the host reboots; the run must resume).
- **Ω ladder (proposed, Lucas to rule):** Ω ∈ {0, 0.5, 1, 2, 4, 8}. The Ω = 0 arm is the Press II reproduction arm: it must reproduce O1 ≈ 1/17 and O2 ≈ 17/17, or the run is suspect before any rotating verdict is read.
- **Cost warning:** ~2.5–3 h per arm on the Press II host ⇒ ~15–18 h for the full ladder. Recommended order: **one-arm pilot first (Ω = 2)**, full ladder only if the pilot moves a diagnostic.
- **New diagnostics (in addition to Press II O1/O2/O3, computed identically):**
  - **R1 — alignment:** mean |cos| between vorticity ω and the extensional eigenvector of the strain tensor, in-window. The mechanism's direct readout: rotation should drive this down.
  - **R2 — columnarity:** ⟨(∂z u)²⟩ / ⟨|∇u|²⟩. Taylor–Proudman predicts this ratio falls as Ω rises.
  - **R3 — enstrophy / ε_max trajectory:** same Stage A gate as Press I/II, per arm, so a "regularized" arm is not a miscalibrated arm.
- **Controls:** same-field phase-shuffle ensemble (M = 100, Press II seeds) at every statistics snapshot, for O1/O3 as before; R1/R2 reported against their own shuffle ensembles too, so a rotation effect is not mistaken for a spectrum effect.
- **Windows / verdict rule (mirrors Press II):** intensification window t ∈ [6, 10], 17 snapshots; separation = statistic beyond its shuffle ensemble's 95th percentile at ≥ 9 of 17. Verdicts read **per arm, per observable**, plus a ladder verdict: monotone fall in R1/R2 with Ω, U-shape, or no response — each filed as measured, none as a failure of the fixture.

## 5. Fences

- **Navier–Stokes remains `not_tested` under every outcome.** A rotating-frame pass shows rotation bends the diagnostics; rotating NS is a different equation from NS, and BMN regularity is a theorem about the rotating system, not a step toward the Clay problem.
- **As a dictionary reading it is Analogy beside a filed negative:** Press II's O1 failed 1/17 at Ω = 0. This fixture tests whether rotation *creates* triadic separation — a different claim from the one Press II refuted, and it must earn its own separation; the Ω = 0 arm does not get re-read as a pass.
- The centrifugal/pressure-gauge point (§0) is a design constraint, not a result: any implementation must show the Coriolis term in the code, and a reviewer checks that no centrifugal term is doing (non-)work in its place.

## 6. Decisions for Lucas (all his)

1. Ω ladder values (proposed {0, 0.5, 1, 2, 4, 8}) — and whether the one-arm pilot (Ω = 2) goes first.
2. Press III inclusion (fold into the Press III / V8-channel joint ruling) or a separate OQ-EXP number.
3. Rotation axis: ẑ as proposed, or another axis — declare before any run.
4. Run home / order behind the Leech pilot (his PC run is primary; Cosmo's host is the backup lane).
5. Whether the Recursive Embankment layering (§7) is written into the preregistration when this is filed, or stays a sketch-level note.

## 7. Recursive Embankment layering (added 2026-11-26, at Lucas's request)

Recursive Embankment — concatenated protection, embankments behind embankments — enters this fixture as **architecture, not physics**. It changes nothing about the Coriolis term or the diagnostics; it governs how the run survives and how its claims are contained. Three layers:

- **Layer 1 — run resilience (the outer embankment).** Each arm runs 2.5–3 h on hosts that reboot. Per-arm checkpoints (Press discipline, §4) sit inside a **ladder-level state file**: which arms are complete, which is in flight, each arm's result JSON path. A dead host or a killed arm loses at most the in-flight arm's current segment — never the ladder. This is the discipline the Leech pilot is living under right now (checkpoint every 512 pivots, resume on relaunch), applied one level up.
- **Layer 2 — claim containment (the inner embankments).** Each Ω arm is a tenant behind its own shell. An arm's verdict is read **only** from its own diagnostics, its own Stage A gate (R3), and its own shuffle ensembles. No borrowing across shells: a strong Ω = 8 arm lends no credibility to Ω = 0.5, and the Ω = 0 reproduction arm's pass certifies the solver, not any rotating claim. A claim crosses a shell — arm → ladder → fixture verdict — only with its evidence packet attached, per STRATA discipline.
- **Layer 3 — failure retention.** A failed or suspect arm (Stage A gate missed, reproduction arm off its Press II numbers) is retained in the ladder record as a failure, not deleted and re-run quietly — the embankment keeps the breach on the map, same as the house keeps its filed negatives.

**Grade fence:** Recursive Embankment itself stands at STRATA **Analogy** until fixture B-1 runs. Including it here does not raise that grade, and this section is a design proposal inside a sketch — it authorizes nothing and preregisters nothing.

## 8. Provenance — the Copilot-era stratum (added 2026-11-26, at Lucas's request)

One piece of the 2026-11-26 Copilot excavation bears directly on this fixture, and it is recorded here so the lineage is on the map:

- **The 8D→fluid channel mapping is the fixture's dictionary ancestor.** Lucas's Unified Harmonic Field Specification (pasted into Copilot 2026-10-19, excavated 2026-11-26 as `files/unified-harmonic-field-spec-v1rc-excavated.md`) carries the bridge table: h→u_x, r→u_y, u→pressure, d→dissipation, τ→time-lagged velocity, **χ→vorticity**, s→density, f→fractal Reynolds number. The rotating-frame idea lives downstream of that table — R1 (vorticity–strain alignment) is a question about the χ channel's fluid image. The mapping is **Copilot-era formulation (Oct 2026), Lucas's authored text** — provenance, not current house record; it supersedes no later ruling and is cited here as archaeology, the same grade as the rest of the excavation.

The rest of the excavation was checked for relevance and **does not belong in this fixture**: Θₚ (the personality operator matrix) is a RelayWorks ancestor — human placement, not fluids; the brain-wave material was brainstorm-only with no artifact; the Tri-Node Orb is hardware. Forcing them into a fluids fixture would be decoration, not structure, so they stay in their own files.
