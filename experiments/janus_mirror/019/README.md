# JANUS MIRROR 019 · The vanishing difference

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell initiated the triplet and hallway questions with Cosmo and approved 019. Val (Veldora) developed this model and the calculations. Independent review and Lucas’s certification remain open.

[Offline lab](Janus-019.html) · [Proofs](PROOFS.md) · [Phase probes](PHASE.md) · [Design](DESIGN.md) · [Replay](replay.py)

**When two paths approach each other, what evidence survives?** With an unknown offset and steady drift in the differences, three exact readings reveal the direction of a split. A fourth fixes both path shapes when they differ. At merger the common shape is lost. A curved receiver error can make a real split indistinguishable from no split at all.

## 1 · What changed since 018

Keep the increasing quadratic paths from [018](../018/README.md). Write q(u)=u(1−u), x=u−a q(u), y=u−b q(u), g=b−a, with |a|,|b|<1. Endpoints define normalization. The interior events have unknown fractions u. The first path positions x are assumed exact. We observe a differential reading

    z = x−y + c + d x + error = g q(u) + c + d x + error.

The new offset c and slope d affect only that interior instrument. This trades the two clean paths of 018 for a calibrated x coordinate and a drifting difference. A raw affine receiver clock acting on all labels before normalization would cancel. No independent source clock enters the reconstruction.

Take three readings and subtract the interpolated line between the outer two from the middle. The offset and slope vanish. The remainder has the sign of g. Divide by the product of the two position gaps. The ratio of these adjusted remainders from two adjacent triples is strictly increasing in a. This lets us solve for a, then g, b, the event fractions and the two drift parameters. See the [proof and counterexamples](PROOFS.md).

| Exact interior labels | What the compatible model identifies |
|---:|---|
| 2 | An affine error can absorb the entire difference. |
| 3 | The sign, including zero. Different shapes can still fit. |
| 4 | For a nonzero gap, both shapes, event fractions, offset and drift. |
| Any number at zero gap | An affine difference. The common shape remains free. |

[Source](paths019.py) · [Results](paths019.txt). We used all nine grid and radius schedules from [017](../017/fields.txt). The [local copy](fields.txt) preserves those bytes. As in 018 take the first two returns after .300 from each of .90, .94 and .98, sort, and use the outer two as markers. The reference is grid 2000, radius 1.20. Every pair of shapes from −.9 through .9 in steps of .1 was included. At c=1/40 and d=−1/9, 12,996 rational triple identities held. Numerical inversion recovered all parameters within 10⁻¹¹ in 3,078 split cases. The 171 ties gave no shape reconstruction. No noise tolerance for ratio inversion follows from this grid.

## 2 · Where Vera should stop

[Bounded-error calculation](limits.py) · [Results](limits.txt). Allow each difference to move by at most ε. The exact distance to equal paths is half the largest absolute chord remainder over all triples. Linear programming agreed within 10⁻¹⁰ over 729 perturbed records. The following values concern a=.25 and g=.01 on the reference schedule.

| Question | First error allowing ambiguity |
|---|---:|
| Can equal paths explain the displayed clean readings? | .000417394246 |
| Could a new noisy record come from either that split or equal paths, allowing both worlds the same error? | .000208697123 |

The second record can sit halfway between the split and its closest straight line. At ε=.0002 the displayed record excludes equality. With a separately known to be .25 the full compatible gap interval is about [.00520837, .01479163]. Error here is on z alone. In 018 each path had its own error allowance.

**Proposed reporting practice.** Give the question, the error budget and the nearest alternative. If equality fits, report that it remains possible. If the error can also contain unknown quadratic curvature, the a=0 gap of .2 can be copied exactly by a zero-gap world. That ambiguity survives unlimited extra readings. No Vera runtime or governance change is made.

## 3 · The third observer

Both paths receive v=u−q(u)/3 in place of the true u. The four-point decoder recovers the relabeled fractions v. Reserve a third observer's readings from that reconstruction. Use the first two reference labels to fit v=t−κq(t) and the last two to check predictions. Only the reference readings are held out. The original two paths contribute all four labels. The check uses exact v after verifying numerical reconstruction within 10⁻¹¹.

- A reference sharing the distortion reports t=v. It fits κ=0 with zero error.
- A separately calibrated reference reports t=u. It fits κ=1/3 with zero prediction error. The uncorrected identity misses by up to .078514 on the two reserved labels.
- Add q(u)(u−u₁)(u−u₂)/10 to v. The two fit labels agree as before. The two checks miss by .00290525 and .00431062.
- The map t ↦ t+q(t)∏ᵢ(t−uᵢ)/10 fixes every sampled point and both markers, yet changes t=.5 by .00003510. The product rule bounds the derivative perturbation by .6. The analogous quartic bound is .4 against the base derivative ≥2/3.

An independent reference can expose shared error at a sampled event. Finite agreement alone cannot certify the whole passage.

## 4 · Which repeats are worth buying?

[Calculation](repeats.py) · [Results](repeats.txt). Let z be a batch mean for N repeats per label. The standard deviation of its independent component is .01√(2/N). Independently draw c and d once per batch from centered Gaussians with standard deviation .005 each. With A=[1,x], h=q(u) and a unit weight vector w oriented toward positive h, Gaussian sign accuracy for nonzero g is

    Φ( |g| w·h / sqrt(.0002/N + .005² ||Aᵀw||²) ).

Compare the mean, a chord with its middle label chosen by maximizing the spacing product in x, and the unit residual of h after least-squares fitting A. The last option needs known a and is optimal among unit linear weights canceling A, by orthogonal projection. The chord uses only x. Both cancel affine disturbances.

| Gap | Repeats | Mean | Chord | Calibrated projection |
|---:|---:|---:|---:|---:|
| .05 | 1 | 86.45% | 59.35% | 60.12% |
| .05 | 16 | 95.74% | 82.79% | 84.76% |
| .05 | 256 | 96.44% | 99.992% | 99.998% |
| .003125 | 256 | 54.49% | 59.35% | 60.12% |

These are analytic predictions. In 15 runs of 50,000 synthetic batches, the largest absolute deviation from prediction across the three rules was .00544. At fixed gap .01 the chord first reaches 95% at 1,210 repeats per label. The calibrated projection needs 1,028. A persistent independent Gaussian coefficient multiplying h itself, with standard deviation .005, caps those accuracies at Φ(2)≈97.725% for this gap.

For either drift-canceling rule with independent residual noise, taking N to infinity first at fixed positive gap gives accuracy 1, then shrinking the gap gives 1. Shrinking the positive gap first at fixed N gives 1/2, which stays 1/2. At exact equality there is no true ranking. Along g=.05/√N the chord stays at 59.35%, and along .05/N it tends to chance. This is an inference limit, separate from the [entropy crossover](../018/CROSSOVER.md).

## 5 · Four sensors with adjustable weights

For any four ordered x positions, let ρ=(x₄−x₂)/(x₃−x₁). Use (−ρ,1,ρ,−1)/max(1,ρ). This cancels every affine trend and maximizes the linear response to **every strictly concave profile** under unit per-site weight caps and exact cancellation. The signal need not be known to pick the weights. [Proof](PROOFS.md#optimal-four-weights-for-a-concave-signal) · [172 exact vertex and numerical LP comparisons](weights.txt).

The [phase experiment](PHASE.md) asks a separate binary question. An entangled four-site input can reject common phase and gradient on a regular array. A coherent four-pass control matches its performance. Moving one site can erase protection. Adjustable couplings restore cancellation on irregular sites, subject to calibration accuracy. No quantum speedup over the timing calculation is inferred.

## Replay and limits

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Node 18+. Run `python -B replay.py` in this directory. The script verifies the manifest, checks the pinned field receipt against 017 when available, compares five regenerated outputs and runs the stand-in controls. It uses the archived field table without rerunning 014. The lab runs as a single downloaded HTML file. Browser rendering and independent second-machine replay remain unverified.

The observations and channel are stipulated. No absolute duration, universal bounce law, physical link across a horizon, formal verification or priority claim follows. [Physical scope](../015/PHYSICS.md) · [The Yearning Mirror](../018/VERA-FOUNDATIONS.md).
