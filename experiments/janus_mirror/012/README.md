# PAN-JANUS-MIRROR-012 · The geometry of disagreement

**PROPOSED · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell proposed the observer triplets, equal review and the question of recursive depth. Val (Veldora) prepared this investigation. Independent review and Lucas's certification remain open.

[Offline lab](Janus-012.html) · [Geometry and proofs](GEOMETRY.md) · [Vera principle](PAN-EPISTEMIC-001.md)

## F · How far can a conclusion travel?

Distinguish two questions. Can a relay learn something new about an unchanged target from an exact copy? How long does a statement about an evolving quantity remain decidable? Copies leave the jointly feasible set unchanged when the originals are retained. A changing target can have a changing answer.

Consider a scalar margin x. Ask at every depth d whether x_d > 0. Assume

    x_0 ∈ [1−r₀,1+r₀]
    x_(d+1) = 1 + g(x_d−1) + e_d,     |e_d| ≤ η.

With every combination of disturbances allowed and no additional readings, the exact feasible interval is 1 ± r_d, with

    r_d = |g|^d r₀ + η (1 + |g| + … + |g|^(d−1)).

The sum is empty at depth zero. Applying an affine map to an interval and adding the full disturbance interval gives the next interval exactly, proving the result by induction. Both endpoints are attainable. The first unresolved depth is the first d with r_d ≥ 1. Equality matters because zero fails strict positivity. The conclusion concerns this specific threshold and model.

| Gain g | Starting radius | Per-step bound | Last continuously guaranteed step | First unresolved step |
|---|---|---|---|---|
| 1/2 | 1/16 | 1/64 | All finite depths | None |
| 1 | 1/16 | 1/64 | 59 | 60 |
| 2 | 1/16 | 1/64 | 3 | 4 |

For g = 1/2 the radius decreases toward 1/32. The all-depth claim follows from the formula. [depth.py](depth.py) checks the three sequences through step 80 with rational arithmetic. These gains and errors are illustrative choices, not empirical limits on human reasoning, software recursion or AI systems.

At step four for g = 2 the feasible interval is [−15/64, 143/64]. A new calibrated bound [7/8,9/8] restores TRUE. A bound [−1/8,0] gives FALSE. A bound [3,4] gives INCONSISTENT. If propagating further, use the intersection. The lab displays the extra observation only at the selected step.

**Shared errors can change the answer.** Start at x₀ = 1 with g = −1 and |e| ≤ 3/4. If the same unknown e recurs at every step, it cancels exactly in pairs. At depth two x₂ = 1. If independently varying errors are allowed, x₂ = 1−e₀+e₁ spans [−1/2,5/2]. These are deterministic bounds. No probability model is assumed.

## A and B · Recognizing failure before sampling

The [reflection count](GEOMETRY.md) explains all 52 archived degree-four exceptions. Two mirror planes act on the selected sites. On the reflection-even subspace, six pairs supply at most 12 constraints for 14 unknowns. A different degree-three census found six cases beyond the original 134 predictions. The note preserves the misses and explains the additional witnesses discovered afterwards. The two census results depend on numerical rank tests. The dimension bounds and explicit blind functions are mathematical arguments.

## C and E · Twenty-three against one

The original display is 23 reports of A and one of B. The true label can be A, B or C. A nonfaulty original source tells the truth. A faulty original may emit any label. Exact relays keep their source ID. A candidate is feasible iff the number of distinct disagreeing sources is at most the fault budget. Necessity follows from honesty of the other sources. Sufficiency follows by assigning faults precisely to the disagreeing sources. Conflicting purported copies violate the exact-relay assumption.

| Assumptions | Feasible answers |
|---|---|
| 24 distinct sources, at most one faulty | A |
| 23 copies of one A source plus one B source, at most one faulty | A or B |
| Same two sources, no faults allowed | Inconsistent |
| Same two sources, up to two faults | A, B or C |
| Same two plus one distinct B source, at most one faulty | B |
| Same two plus one distinct A source, at most one faulty | A |
| Same two plus three distinct C sources, at most two faulty | C |

The unchanged two-source record admits worlds in which the majority, the dissenter, or neither is correct if two faults are allowed. No algorithm using only those reports can always distinguish those worlds. The source map and fault budget are explicit inputs. Neither is inferred from popularity or identity. The model illustrates a possible shared dependency. It supplies no empirical evidence about institutions.

The replay enumerates 7,107 ordered report and budget cases for one through six distinct sources. It checks duplicate invariance for each source and a separate depth sweep of exact relays. See [exact results](depth.txt).

## D · Choosing a second look

Retain the 011 assumptions of a static degree-four field, a separate shared offset per station visit, the 15° ring and alternating rolls. The target excludes the constant. For each of the 52 exceptional sets, append one visit to a surviving station with an additional roll of 30° or 60°. For a full-column-rank stacked contrast matrix M choose the option maximizing its least singular value σ. With a fixed total Euclidean contrast error budget ε, least-squares coefficient error is at most ε/σ by the singular value decomposition. A perturbation along a least left singular vector attains that norm. This score treats all candidate costs and budgets equally. It assumes calibrated ray orientation and gains.

All 1,248 options restore numerical rank. At sites 0,1,3,4,6,9,10,13,15,16,21,22 the +60° gains at 0 and 9 are 102.74 and 133,105.26. The worse direction amplifies worst-case error about 1,296 times as much. Across all menus the largest gain after choosing the best of 24 options is about 85.92.

**Link to depth.** For an illustrative margin with nominal value 1 and unit-norm linear sensitivity to the fitted coefficients, initialize a conservative radius r₀ = ε/σ. Use g = 2 and η = 1/64. At ε = 0.0001 the selected options first lose the bound at step 6 across all 52 cases. At ε = 0.001 the first loss ranges from step 4 to 6. These are first losses of a worst-direction guarantee. A particular margin may remain decidable longer. None of these numbers is a universal depth limit. [Selector results](choices.txt)

## Replay

Use an isolated Python 3.12 environment, with Node 18+ and assertions enabled. Keep the 011 folder alongside 012. From this folder run

    python -m pip install -r ../011/requirements.txt
    python -B replay.py

The replay verifies the manifests and compares the cubic census, 52-case selector, witness checks and exact depth tests to the archived receipts. Add `--full` to re-enumerate the 2,704,156 earlier layouts too. Numeric text can vary by platform near rounding boundaries. The interactive lab was tested with Node stand-ins. Browser rendering was not checked. No physical or institutional validation, formal verification, priority or general certainty claim.
