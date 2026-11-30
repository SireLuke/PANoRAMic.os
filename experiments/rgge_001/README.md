# RGGE-001 — Recursive Golden Gosset Embedding

Status: bounded experimental implementation; final-head CI evidence pending.
Concept: maintainer's bipolar Fibonacci–Lucas funnel and recursive E8 proposal;
implementation assisted by Veldora. No production wiring.

## Model
Use the 240 doubled integer E8 roots (norm squared 8), normalized by sqrt(8).
An address selects one root per level. Sum rotated roots with weights lambda^j.
Four orthogonal coordinate planes rotate at multiples of a depth-dependent phase.
The coupled phase is golden-angle depth plus gain times the unrolled funnel's
atan2 angle. Gain zero is the uncoupled control. Both chirality signs are tested.
This is a chosen coordination rule, not a unique mathematical correspondence.
Negating every root address negates the output. Local shell Gram matrices are
preserved by orthogonal transforms up to floating-point error. Global lattice
integrality and full E8 Weyl symmetry are not asserted.

## Separation
Unit root minimum distance is 1. At the first differing address digit, the
normalized separation lower bound is 1 - 2 sum(lambda^j) over remaining levels.
For infinite tails the bound is 1 - 2 lambda/(1-lambda), positive for lambda < 1/3.
Golden lambda = phi^-2 guarantees depth-two separation but the infinite bound
is negative. A negative bound is not evidence of a collision. The depth-two
census factors differences into two root-difference sets and evaluates all
combinations numerically; it is not an exact algebraic collision certificate.
Deeper census is deferred.

## Reproduce
From repository root, Python 3.12:
```sh
python -m pip install numpy==2.2.6
python experiments/rgge_001/rgge.py
python experiments/rgge_001/coupled.py --census
python experiments/rgge_001/seed_storage.py
python experiments/rgge_001/compare_storage.py
python experiments/rgge_001/geometry_metrics.py
```
CI archives JSON, environment and hashes. Fifteen authored tests.
Seed encoding is 1920 bytes (offset binary), one byte per address digit.
Explicit coordinate storage is 64 bytes per address. Neither estimate includes
all runtime overhead or independently modified descendant states.
Benchmark compares identical sampled addresses and separates build and lookup
times. Tracemalloc peak covers cache construction only, not total process RSS.
No speedup claim until measured. Sparse overrides and persistent state storage
remain future work.

## Interface and boundaries
geometry_metrics exports radius, depth, inversion residual and canonical V8
order (h,R,u,d,tau,chi,s,f). No assignment to V8 semantic coordinates is made.
ChiralDNA/ChiralVoid is a candidate Janus Hydra consumer, not an implemented
translator or a UHFE/UDFE coupling. No physical claim.

## Acceptance
All five scripts pass on final PR head; inspect eight census configurations,
coordinate agreement, timings, and artifact hashes before accepting the
bounded experiment. Earlier green CI is maintainer-reported, not independently
verified here. Fluid dynamics, adaptive conservative meshes, orbital mechanics,
deeper collision certification and production integration are separate future
milestones. See pan-fractal-kernel PAN_V9_AFFINE_E8_EXPERIMENT.md for the
distinction between continuous rotations and lattice symmetries.
