# RGGE-001 — Recursive Golden Gosset Embedding

Status: bounded experimental implementation; final-head workflow passed and archived numerical evidence inspected. Checkout provenance caveat below.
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
Final PR #214 head `bbac458a5536283598eac9b6c9f85ba98912ba9d` has a successful [bounded validation run](https://github.com/SireLuke/PANoRAMic.os/actions/runs/46353876872). On 2026-11-30 the downloaded artifact 15347900009 matched the published archive SHA-256 `286f23a01026bf4a41e32728d84865171f13ed1e6d996c7a2b6583635bcd1a37`; all four JSON checksums matched. The environment records checkout `93bb5924069db38b5be0f03fd70c6fd10c2548b9`; the artifact metadata identifies the PR head above, but the checkout parent relationship has not been independently established. Environment.txt is covered by the archive digest, not the internal JSON manifest.

Eight depth-two census configurations (57,600 addresses each, 9,361 root differences) were inspected. Both chirality signs give the same reported minima for each configuration:

| Gain | Ratio | Numerical minimum |
|---:|---:|---:|
| 0 | 0.3 | 0.3 |
| 1 | 0.3 | 0.3 |
| 0 | phi^-2 | 0.24814958995180061 |
| 1 | phi^-2 | 0.3556678507144168 |

The sampled comparison reports exact floating-point agreement, 4,096 cached addresses (262,144 coordinate bytes), 10,000 queries, 0.20884 s cache construction, 0.00798 s cached queries and 0.15824 s lazy queries. These are single-run timings, not general speedup or memory claims. The geometry and storage payloads retain the negative golden infinite-tail bound and procedural storage caveats. Numerical evidence does not establish continuous-frame depth-three certification.

 Fluid dynamics, adaptive conservative meshes, orbital mechanics,
deeper collision certification and production integration are separate future
milestones. See pan-fractal-kernel PAN_V9_AFFINE_E8_EXPERIMENT.md for the
distinction between continuous rotations and lattice symmetries.
