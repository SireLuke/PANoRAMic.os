# PAN-ARCHIVE-RECOVERY-002 — historical reconciliation

Date: 2026-12-17. Prepared by Val at the maintainer's direction. Status: research draft, not certified. Base: d371e3aed76e4649bcbd415cd37d1a35c79516b3.

## Authority and retention

The maintainer confirms that the older conceptual work and failures should be retained, but the current reviewed workflow and its canonical contracts govern. Historical diagrams, exports and AI-assisted prose are provenance, not specifications that override current contracts. No automatic promotion, replacement, deletion, or merge is authorized by this note. Raw personal exports, unrelated personal material and archive manifests remain private. Source fingerprints identify selected technical artifacts without publishing original archives. A timestamp establishes an archived occurrence, not exclusive invention priority or authorship. Exact duplicate content may share a hash; retain dated occurrences and distinct versions.

## Reconciliation ledger

| Historical thread | Current disposition | Evidence / next gate |
|---|---|---|
| V8 v1.0 frozen draft: recursive depth unbounded; tau temporal offset | Superseded operational ranges and tau meaning | ARCHITECTURE.md, STRATA contract: R and tau in [0,1], tau persistence, chi signed [-1,1]; kernel owns schema. Preserve historical definitions as historical only. |
| UHVE v3.6: measurement map, explicit benchmark domain/boundary/time/initial data; separate structure/stability outputs | Recover as protocol candidate, not a physical law | Define units, operational measurements, thresholds and missing-data policy before tests. |
| Historical 0–10 reviewer scores and complement formula | Historical incompatibility | Direct example F1=0, F4=10 gives (0+1-10)/2=-4.5; dividing declared 0–10 magnitude inputs by 10 before complement gives 0. No inferred mapping of signed chirality. |
| V8 exploratory clustering | Existing harness retained | tools/validation/pan_v8_validation_harness.py fits medians/scaler/K-means on development only, assigns blind systems without refit, rejects split overlap. Its descriptive agreement and selected k are explicitly exploratory. No current rubric defect inferred from historical prompt. |
| Formation minus decoherence vs Janus complement defect | Distinct derived quantities | H-D and H+D-1 differ in general; at H=D=0, first is 0 and second is -1. LEGEND.md explicitly defines the latter for paired heads. |
| Historical solver names assigned seeded proxy features | Synthetic-only | Not outputs from named physical solvers. Never treat as measured or empirical evidence. |
| Theta personalized operator | Historical speculative proposal | Invertible matrix identity is algebraic only; define domain, dimensions and measurable observables. No established astrology or consciousness mechanism. |
| PATIENCE cellular geometry / whole-cell simulation | Candidate research direction | Begin with public benchmark state trajectories and comparison to conventional spatial/network features. No clinical, metaphysical, or hardware-performance claim. |
| Hydra, NAHT, ABOM, Chronos, E8/Leech | Reconcile, don't reintroduce older implementations wholesale | Current references and modules already exist; compare exact versions and preserve current evidence grades. |
| Historical hardware and materials concepts | Concept only | No claim of fabricated device or physical validation. |

## Historical negative evidence (reported, not replayed here)

The archived UH/UDFE conjoined architecture audit reports KdV grid spacing L/N for coordinates on [-L,L), non-finite explicit Euler trajectory at dt=1e-3, and relative mass drift about 2.63 with clipping. It also reports a Schwarzschild grid failing to bracket the horizon in SI units, an incomplete Cartesian curl in Faraday induction, and a cellular automaton whose five active cells collapse to one and then zero. These are historical audit reports about supplied algorithms, not established defects in current main. Preserve them as regression candidates; locate the exact historical implementation and compare before remediation. No negative evidence is revoked by a later successful result on a different model.

## Bounded archival replay (this intake)

Reviewed the archived 1D nondimensional periodic coupled UH/UDFE prototype `pan_uhudfe.py` before executing its local numerical routines. The full historical test suite exceeded a 20-second tool execution limit; no full-suite verdict is claimed. A separate bounded probe used N=32, L=2*pi, T=0.5, default Params (lambda=0, beta=1), UH=.5+.2 sin(x), UD=.5+.3 cos(x), Phi=exp(-(x-pi)^2/.3), V=0, Psi=.05+.02 cos(x), record=1000. Budget drift is max absolute recorded B-B0 divided by B0.

| dt | Relative maximum recorded budget drift | Returned minimum Psi | Absolute difference between returned formation energy and last recorded E |
|---:|---:|---:|---:|
| 0.01 | 0.009158278185771179 | 0.04270652966447697 | 0.0008855556787847885 |
| 0.005 | 0.004622265881732995 | 0.042503810064871604 | 0.0005592029673964216 |
| 0.0025 | 0.002322451872974626 | 0.042404300533383975 | 0.0003098821074913882 |

Observed near-first-order reduction of recorded budget drift and positive returned Psi on these three inputs only. Not a PDE convergence proof, universal physical validation, or current implementation test. Code inspection finds a separate endpoint defect: solve loops over range(nst+1), records before each update, and still updates after recording time T; returned arrays are one step beyond the last recorded time for this fixture. Retain original bytes privately; a future corrected implementation must stop before the extra update and assert time alignment. The archived KdV audit concerns a different algorithm and is not contradicted by this replay.

Reproduction (run only on the reviewed archived source with the fingerprint below):
```python
import pan_uhudfe as m
import numpy as np
N=32
x, dx = m.grid(N)
UH=.5+.2*np.sin(x)
UD=.5+.3*np.cos(x)
Phi=np.exp(-(x-np.pi)**2/.3)
V=np.zeros(N)
Psi=.05+.02*np.cos(x)
for dt in (.01,.005,.0025):
    a,b,c,r=m.solve(N,.5,dt,UH,UD,Phi,V,Psi,m.Params(),record=1000)
    B=np.array([i["B"] for i in r])
    print(dt, max(abs(B-B[0]))/B[0], c.min(), r[-1]["t"],
          abs(m.energy(a,b,UH-.5,m.Params(),dx)-r[-1]["E"]))
```

## Technical source fingerprints (SHA-256 of original bytes)

- UHVE v3.6 Formal Specification.txt: 51ab3c55e9dfe0359587a6353206eaabcc1b7130519eb376b1d15b50ed50b789
- V8 Canonical Specification.txt: 0fb0920b89175e525864bbf98ab902022c956e3eedcfda5a5b2f8185f7c9e905
- PAN_UH_UDFE_Conjoined_Architecture_Audit: 1fbb00d4495b39e75c87aa4d11050a4e25a7748307efde0f4e28d00c59fe612e
- pan_uhudfe.py: bad913695dea97b0776631234c638efa687d0162e78ebbf3d99b30d8b273e2cd

Current reference: [architecture](../../ARCHITECTURE.md), [legend](../../LEGEND.md), [validation harness](../../tools/validation/pan_v8_validation_harness.py). Original export privately retained; public replay depends on obtaining the matching historical code, not supplied in this draft.

## Next gates

1. Recover explicit measurement rubrics with versioned normalization and uncertainty; compare with kernel-owned current schema.
2. Locate current solver counterparts; use endpoint alignment, invariant drift, analytical controls, timestep refinement and no-coupling ablations, including negative controls.
3. Build a separate PATIENCE benchmark proposal using observable cellular geometry and conventional baselines; hold out biological and philosophical claims.
4. Continue cross-repository archival diffs and prioritize unique research over already implemented items. Independent review and maintainer certification remain separate.
